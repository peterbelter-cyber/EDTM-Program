#!/usr/bin/env python3
"""Read-only independent closeout checks; writes only audit receipts."""
from pathlib import Path
import argparse,csv,json,hashlib,math,statistics,collections
R=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--report',type=Path,default=R/'audit/INDEPENDENT_CLOSEOUT_CHECKS.json',help='Receipt output path; supply another filename to preserve an existing receipt.')
report_path=parser.parse_args().report
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f: return list(csv.DictReader(f))
def num(r,k): return float(r[k])
manifest=json.loads((R/'audit/RUN_MANIFEST.json').read_text())
initial=json.loads((R/'audit/INITIAL_RUN_MANIFEST.json').read_text())
atomic=json.loads((R/'audit/ATOMIC_EXPORT_RECHECK.json').read_text())
graph=json.loads((R/'verification/GRAPH_INVARIANT_VERIFICATION.json').read_text())
receipt={'verdict':'PASS','source_checks':[],'manifest_checks':{},'scientific_scenarios':[]}
comment='/* Keep contributions of surviving neighbors at this vacant cell. */'
for p in sorted((R/'source').glob('*.cpp')):
 b=R/'baseline/source'/p.name
 assert b.read_text().count('N[i]=0;near[i]=0;if(totaldeg')==1
 assert p.read_text()==b.read_text().replace('N[i]=0;near[i]=0;if(totaldeg','N[i]=0;'+comment+'if(totaldeg')
 matching=[g for g in graph['corrected_variants'] if g['source']==p.name]
 assert len(matching)==1 and matching[0]['corrected_sha256']==sha(p) and matching[0]['regression_passed']
 # Historical command paths remain provenance after the package is moved.
 # Match the source's filename AND verified current content hash instead.
 comp=[c for c in manifest['compile'] if c['source_sha256']==sha(p) and any(Path(arg).name==p.name for arg in c['command'])]
 assert len(comp)==1 and comp[0]['source_sha256']==sha(p)
 receipt['source_checks'].append({'source':p.name,'sha256':sha(p),'sole_semantic_change_confirmed':True,'matches_graph_test_and_final_compile':True})
assert all(j['returncode']==0 for j in manifest['jobs'])
assert sum(j['count'] for j in manifest['jobs'])==834==manifest['paired_histories_executed']
old_outputs={x['file']:x for x in initial['outputs']}
assert len(manifest['outputs'])==22
for out in manifest['outputs']:
 p=R/out['file']; actual=rows(p)
 assert len(actual)==out['rows'] and sha(p)==out['sha256']
 assert out['sha256']==old_outputs[out['file']]['sha256']
 assert all(None not in row and None not in row.values() for row in actual)
assert atomic['all_22_raw_endpoint_files_identical_between_runs']
assert len(manifest['trajectory_outputs'])==50==atomic['complete_trajectories']
for out in manifest['trajectory_outputs']:
 p=R/out['file']; tr=rows(p)
 assert len(tr)==601==out['rows'] and sha(p)==out['sha256']
 assert [int(t['years']) for t in tr]==list(range(0,300001,500))
 assert all(None not in t and None not in t.values() for t in tr)
receipt['manifest_checks']={'final_endpoint_files':22,'endpoint_files_identical_to_first_run':22,'complete_trajectories':50,'trajectory_rows_each':601,'executions_per_runner_invocation':834,'repeated_runner_invocation_adds_no_independent_scientific_replicates':True,'manifest_sha256':sha(R/'audit/RUN_MANIFEST.json'),'atomic_export_recheck_sha256':sha(R/'audit/ATOMIC_EXPORT_RECHECK.json')}
specs={'STATIC_ZERO':100,'STOCH_1000':150,'STOCH_NOSW':100,'STOCH_500':40,'STOCH_2500':40,'STOCH_NORESOURCE':60,'STOCH_NODISCONT':60,'STOCH_NOP':20,'STOCH_DT10':30,'STOCH_DT4':20,'OFF005':30,'OFF010':30,'OFF015':30,'OFF020':30,'OFF025':20,'OFF030':20}
assert sum(specs.values())==780
for name,count in specs.items():
 after=rows(R/'raw'/f'{name}.csv'); before=rows(R/'baseline/raw'/f'{name}.csv')
 assert [int(x['rep']) for x in after]==list(range(count))
 assert [int(x['rep']) for x in before]==list(range(count))
 for row in after:
  for k,v in row.items():
   if k!='scenario': assert math.isfinite(float(v)),(name,k,v)
  for arm in ['H','N']:
   assert not num(row,arm+'_cov0')>0 or num(row,arm+'_invent0')>=0
   assert not num(row,arm+'_invent0')>=0 or (num(row,arm+'_support0')>=0 and num(row,arm+'_invent0')>=num(row,arm+'_support0'))
 def stats(data):
  d={}
  for arm in ['H','N']:
   d[arm+'_support']=sum(num(x,arm+'_support0')>=0 for x in data)
   d[arm+'_invention']=sum(num(x,arm+'_invent0')>=0 for x in data)
   d[arm+'_retention']=sum(num(x,arm+'_cov0')>0 for x in data)
   d[arm+'_mean']=statistics.mean(num(x,arm+'_final') for x in data)
   d[arm+'_median']=statistics.median(num(x,arm+'_final') for x in data)
  d['geometric_ratio']=math.exp(statistics.mean(math.log(num(x,'H_final')/num(x,'N_final')) for x in data))
  return d
 receipt['scientific_scenarios'].append({'scenario':name,'pairs':count,'before':stats(before),'after':stats(after)})
after=rows(R/'raw/STOCH_1000.csv'); before=rows(R/'baseline/raw/STOCH_1000.csv')
receipt['central_retention_switches']=[{'rep':int(a['rep']),'before':num(b,'H_cov0')>0,'after':num(a,'H_cov0')>0} for a,b in zip(after,before) if (num(a,'H_cov0')>0)!=(num(b,'H_cov0')>0)]
Nkeys=[k for k in after[0] if k.startswith('N_')]
assert all(float(a[k])==float(b[k]) for a,b in zip(after,before) for k in Nkeys)
receipt['all_central_higher_cost_arm_fields_unchanged']=True
no_cost=rows(R/'raw/STOCH_NOP.csv')
paired=[(k,'N_'+k[2:]) for k in no_cost[0] if k.startswith('H_') and 'N_'+k[2:] in no_cost[0]]
assert len(paired)==23
assert all(float(x[h])==float(x[n]) for x in no_cost for h,n in paired)
assert all(float(x['ratio'])==1 for x in no_cost)
receipt['equal_cost_symmetry']={'pairs':20,'matched_fields_per_pair':23,'all_equal':True,'all_ratios_exactly_one':True}
assert (R/'raw/REPLAY_A.csv').read_bytes()==(R/'raw/REPLAY_B.csv').read_bytes()
for typ,main,count in [('STATIC','STATIC_ZERO',20),('STOCHASTIC','STOCH_1000',30)]:
 tr=rows(R/'raw'/f'TRAJECTORY_{typ}_SUMMARIES.csv'); end=rows(R/'raw'/f'{main}.csv')[:count]
 assert len(tr)==count
 assert all(float(a[k])==float(b[k]) for a,b in zip(tr,end) for k in a if k!='scenario')
receipt['trajectory_exports_are_overlapping_replicates']={'static':20,'stochastic':30,'endpoint_numeric_parity':True}
report_path.parent.mkdir(parents=True,exist_ok=True)
report_path.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'verdict':'PASS','scientific_scenarios':len(specs),'scenario_replicate_pairs':sum(specs.values()),'overlapping_trajectory_pairs':50,'additional_audit_executions':4,'central_after':next(x['after'] for x in receipt['scientific_scenarios'] if x['scenario']=='STOCH_1000'),'central_retention_switches':receipt['central_retention_switches'],'equal_cost_symmetry':receipt['equal_cost_symmetry']},indent=2))
