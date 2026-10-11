#!/usr/bin/env python3
"""Rebuild and replay the affected S1 component with its archived settings/seeds."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse, csv, hashlib, json, os, platform, subprocess, time

ROOT = Path(__file__).resolve().parent
SPECS = [
    ('STATIC_ZERO',100,0,0,'static_zero',40,'main'),
    ('STOCH_1000',150,0,0,'stochastic_zero_mean',40,'main'),
    ('STOCH_NOSW',100,0,0,'stochastic_no_switch',40,'main'),
    ('STOCH_500',40,0,0,'stochastic_zero_mean',20,'main'),
    ('STOCH_2500',40,0,0,'stochastic_zero_mean',100,'main'),
    ('STOCH_NORESOURCE',60,0,0,'stochastic_no_resource',40,'main'),
    ('STOCH_NODISCONT',60,0,0,'stochastic_no_discontinuity',40,'main'),
    ('STOCH_NOP',20,0,1,'stochastic_zero_mean',40,'main'),
    ('STOCH_DT10',30,0,0,'stochastic_zero_mean',40,'dt10'),
    ('STOCH_DT4',20,0,0,'stochastic_zero_mean',40,'dt4'),
    ('OFF005',30,.005,0,'stochastic_zero_mean',40,'main'),
    ('OFF010',30,.010,0,'stochastic_zero_mean',40,'main'),
    ('OFF015',30,.015,0,'stochastic_zero_mean',40,'main'),
    ('OFF020',30,.020,0,'stochastic_zero_mean',40,'main'),
    ('OFF025',20,.025,0,'stochastic_zero_mean',40,'main'),
    ('OFF030',20,.030,0,'stochastic_zero_mean',40,'main'),
    ('TRAJECTORY_STATIC_SUMMARIES',20,0,0,'trajectory_static',40,'main'),
    ('TRAJECTORY_STOCHASTIC_SUMMARIES',30,0,0,'trajectory_stochastic',40,'main'),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--workers',type=int,default=6)
    parser.add_argument('--skip-compile',action='store_true'); args=parser.parse_args()
    for d in ['raw','analysis','bin','audit','logs','raw/chunks','work']:(ROOT/d).mkdir(parents=True,exist_ok=True)
    bins={}; sources={}; compile_records=[]
    for kind,suffix in [('main',''),('dt10','_dt10'),('dt4','_dt4')]:
        source=ROOT/'source'/f'zero_mean_slack_integrated_model{suffix}.cpp'
        binary=ROOT/'bin'/f's1_corrected{suffix}'; bins[kind]=binary; sources[kind]=sha(source)
        cmd=['c++','-std=c++17','-O3','-DNDEBUG',str(source),'-o',str(binary)]
        if not args.skip_compile:subprocess.run(cmd,check=True,capture_output=True,text=True)
        compile_records.append({'command':cmd,'source_sha256':sources[kind],'binary_sha256':sha(binary)})
    jobs=[]
    for name,n,slack,nop,scenario,regime,kind in SPECS:
        for start in range(0,n,10):
            jobs.append({'name':name,'count':min(10,n-start),'start':start,'slack':slack,'no_penalty':nop,'scenario':scenario,'regime_generations':regime,'kind':kind})
    for name,scenario,start in [('REPLAY_A','stochastic_zero_mean',888),('REPLAY_B','stochastic_zero_mean',888),('NEW_STATIC_AUDIT','static_zero',777),('smoke','stochastic_zero_mean',0)]:
        jobs.append({'name':name,'count':1,'start':start,'slack':0,'no_penalty':0,'scenario':scenario,'regime_generations':40,'kind':'main'})
    def run(job):
        out=f"chunks/{job['name']}_{job['start']:04d}.csv"
        work=ROOT/'work'/f"{job['name']}_{job['start']:04d}"
        for d in ['raw','analysis']:(work/d).mkdir(parents=True,exist_ok=True)
        cmd=[str(bins[job['kind']]),str(work),'output.csv',str(job['slack']),str(job['count']),str(job['start']),str(job['no_penalty']),job['scenario'],str(job['regime_generations']),'.025']
        begin=time.monotonic();p=subprocess.run(cmd,capture_output=True,text=True)
        rec={**job,'command':cmd,'returncode':p.returncode,'seconds':time.monotonic()-begin,'stderr':p.stderr}
        if p.returncode:raise RuntimeError(json.dumps(rec))
        file=work/'raw/output.csv'
        with file.open() as f:rows=list(csv.DictReader(f))
        assert [int(r['rep']) for r in rows]==list(range(job['start'],job['start']+job['count'])),job
        assert all(None not in row and None not in row.values() for row in rows),job
        trajectory_receipts=[]
        if job['scenario'].startswith('trajectory_'):
            for rep in range(job['start'],job['start']+job['count']):
                trajectory=work/'analysis'/f"{job['scenario']}_{rep}.csv"
                with trajectory.open() as f:trows=list(csv.DictReader(f))
                assert len(trows)==601,(trajectory,len(trows))
                assert all(None not in row and None not in row.values() for row in trows),trajectory
                assert [int(row['years']) for row in trows]==list(range(0,300001,500)),trajectory
                trajectory_receipts.append({'file':str(Path('analysis')/trajectory.name),'rows':601,'sha256':sha(trajectory)})
                os.replace(trajectory,ROOT/'analysis'/trajectory.name)
        rec['trajectory_outputs']=trajectory_receipts
        rec['output_sha256']=sha(file)
        os.replace(file,ROOT/'raw'/out)
        return rec
    begin=time.monotonic(); records=[]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures=[pool.submit(run,j) for j in jobs]
        for future in as_completed(futures):
            records.append(future.result())
            if len(records)%10==0 or len(records)==len(jobs):print(f'Completed {len(records)}/{len(jobs)} chunks',flush=True)
    expected={s[0]:s[1] for s in SPECS};expected.update(REPLAY_A=1,REPLAY_B=1,NEW_STATIC_AUDIT=1,smoke=1)
    outputs=[]
    for name in expected:
        rows=[];fields=None
        for job in sorted((r for r in records if r['name']==name),key=lambda r:r['start']):
            file=ROOT/'raw/chunks'/f"{name}_{job['start']:04d}.csv"
            with file.open() as f:
                reader=csv.DictReader(f);fields=reader.fieldnames;rows.extend(reader)
        assert len(rows)==expected[name]
        file=ROOT/'raw'/f'{name}.csv'
        with file.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
        outputs.append({'file':str(file.relative_to(ROOT)),'rows':len(rows),'sha256':sha(file)})
    assert (ROOT/'raw/REPLAY_A.csv').read_bytes()==(ROOT/'raw/REPLAY_B.csv').read_bytes()
    trajectory_outputs=[t for r in records for t in r['trajectory_outputs']]
    assert len(trajectory_outputs)==50
    for t in trajectory_outputs:assert sha(ROOT/t['file'])==t['sha256'],t
    receipt={'source':'S1 v1.7 camp_scale_zero_mean_slack, neighbor-cache repair only','settings_changed':['Removal no longer erases surviving-neighbor contributions at vacant cell'],'seed_rule':'8800007 + 7919*rep; land+11, environment+1, both lineages+2','compiler':subprocess.check_output(['c++','--version'],text=True).splitlines()[0],'platform':platform.platform(),'workers':args.workers,'elapsed_seconds':time.monotonic()-begin,'compile':compile_records,'jobs':records,'outputs':outputs,'paired_histories_executed':sum(expected.values()),'deterministic_replay':'PASS'}
    receipt['trajectory_outputs']=trajectory_outputs
    (ROOT/'audit/RUN_MANIFEST.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'status':'COMPLETE','seconds':receipt['elapsed_seconds'],'pairs':receipt['paired_histories_executed'],'outputs':len(outputs)}),flush=True)

if __name__=='__main__':main()
