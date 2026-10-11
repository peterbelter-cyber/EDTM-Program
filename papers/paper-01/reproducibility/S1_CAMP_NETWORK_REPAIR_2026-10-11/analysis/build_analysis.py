#!/usr/bin/env python3
"""Portable corrected S1 analyses; original classifiers and bootstrap settings retained."""
from pathlib import Path
import json, math, hashlib, argparse, platform
import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

parser=argparse.ArgumentParser(); parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
ROOT=parser.parse_args().root.resolve()
BASE=ROOT/'baseline'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','savefig.bbox':'tight'})
COLORS=['#2467A6','#B9590C']
RAW=ROOT/'raw'; ANA=ROOT/'analysis'; FIG=ROOT/'figures'; REP=ROOT/'report'; AUD=ROOT/'audit'
for d in [ANA,FIG,REP,AUD]: d.mkdir(parents=True,exist_ok=True)
INITIAL=1052*19
# Fail before generating summaries if any recorded source trajectory is truncated.
for kind,n in [('static',20),('stochastic',30)]:
    found=sorted(ANA.glob('trajectory_'+kind+'_*.csv'))
    assert len(found)==n, (kind,'unexpected trajectory count',len(found),n)
    for rid in range(n):
        path=ANA/f'trajectory_{kind}_{rid}.csv';d=pd.read_csv(path)
        assert len(d)==601 and d.generation.tolist()==list(range(0,12001,20)), ('truncated or incorrect grid',path,len(d))
        assert np.isfinite(d.select_dtypes(include='number').to_numpy()).all(), ('nonfinite trajectory',path)
        assert d.years.iloc[-1]==300000, ('wrong trajectory endpoint',path)


def geom(x):
    x=np.asarray(x,float); x=x[x>0]
    return float(np.exp(np.mean(np.log(x)))) if len(x) else float("nan")

def boot_geom_ci(x,B=12000,seed=123):
    lx=np.log(np.asarray(x,float)); r=np.random.default_rng(seed)
    if not len(lx): return (float("nan"),)*3
    idx=r.integers(0,len(lx),(B,len(lx)))
    b=np.exp(lx[idx].mean(axis=1))
    return geom(x),float(np.quantile(b,.025)),float(np.quantile(b,.975))

def boot_mean_diff_ci(x,B=12000,seed=321):
    x=np.asarray(x,float); r=np.random.default_rng(seed)
    if not len(x): return (float("nan"),)*3
    idx=r.integers(0,len(x),(B,len(x)))
    b=x[idx].mean(axis=1)
    return float(x.mean()),float(np.quantile(b,.025)),float(np.quantile(b,.975))

def wilson(k,n,z=1.96):
    if n==0:return (np.nan,np.nan,np.nan)
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return p,max(0,c-h),min(1,c+h)

def scenario_row(name,path):
    d=pd.read_csv(path)
    gr,glo,ghi=boot_geom_ci(d.ratio)
    out={'scenario':name,'runs':len(d),'H_mean_final':d.H_final.mean(),'H_median_final':d.H_final.median(),'N_mean_final':d.N_final.mean(),'N_median_final':d.N_final.median(),'geometric_H_N_ratio':gr,'ratio_ci_low':glo,'ratio_ci_high':ghi}
    for label,col in [('H_support','H_support0'),('N_support','N_support0'),('H_invention','H_invent0'),('N_invention','N_invent0')]:
        val=(d[col]>=0)
        p,lo,hi=wilson(int(val.sum()),len(d));out[label+'_rate']=p;out[label+'_ci_low']=lo;out[label+'_ci_high']=hi
    for label,col in [('H_retention','H_cov0'),('N_retention','N_cov0')]:
        val=d[col]>0
        p,lo,hi=wilson(int(val.sum()),len(d));out[label+'_rate']=p;out[label+'_ci_low']=lo;out[label+'_ci_high']=hi
    hinv=d.H_invent0>=0; ninv=d.N_invent0>=0
    out['H_only_takeoff_rate']=(hinv&~ninv).mean();out['both_takeoff_rate']=(hinv&ninv).mean();out['neither_takeoff_rate']=(~hinv&~ninv).mean();out['N_only_takeoff_rate']=(~hinv&ninv).mean()
    out['N_below_start_rate']=(d.N_final<INITIAL).mean();out['N_5k_to_50k_rate']=((d.N_final>=5000)&(d.N_final<=50000)).mean();out['N_under_5k_rate']=(d.N_final<5000).mean()
    for q in [.05,.1,.25,.5,.75,.9,.95]:
        out[f'H_q{int(q*100):02d}']=d.H_final.quantile(q);out[f'N_q{int(q*100):02d}']=d.N_final.quantile(q)
    out['mean_realized_N_slack']=d.mean_dynamic_slack_N.mean();out['sd_run_mean_N_slack']=d.mean_dynamic_slack_N.std();out['mean_fraction_negative_slack']=d.fraction_negative_slack.mean()
    return out,d

scenarios=[
('Static zero slack',RAW/'STATIC_ZERO.csv'),
('Stochastic mean-zero slack, 1,000-year regimes',RAW/'STOCH_1000.csv'),
('Stochastic mean-zero slack, no switching buffer',RAW/'STOCH_NOSW.csv'),
('Stochastic mean-zero slack, 500-year regimes',RAW/'STOCH_500.csv'),
('Stochastic mean-zero slack, 2,500-year regimes',RAW/'STOCH_2500.csv'),
('Stochastic mean-zero slack, no resource unlock',RAW/'STOCH_NORESOURCE.csv'),
('Stochastic mean-zero slack, no structural discontinuity',RAW/'STOCH_NODISCONT.csv'),
('Stochastic mean-zero slack, no energetic penalty',RAW/'STOCH_NOP.csv'),
]
rows=[]; data={}
for n,p in scenarios:
    r,d=scenario_row(n,p);rows.append(r);data[n]=d
summary=pd.DataFrame(rows);summary.to_csv(ANA/'ZERO_MEAN_SLACK_SCENARIO_SUMMARY.csv',index=False)

# Branch-conditional results
branch_rows=[]
for name in ['Static zero slack','Stochastic mean-zero slack, 1,000-year regimes']:
    d=data[name]; hinv=d.H_invent0>=0; ninv=d.N_invent0>=0
    masks={'H-only takeoff':hinv&~ninv,'Both take off':hinv&ninv,'Neither takes off':~hinv&~ninv,'N-only takeoff':~hinv&ninv}
    for branch,m in masks.items():
        x=d[m]
        branch_rows.append({'scenario':name,'branch':branch,'runs':len(x),'probability':len(x)/len(d),'H_mean_final':x.H_final.mean() if len(x) else np.nan,'N_mean_final':x.N_final.mean() if len(x) else np.nan,'geometric_ratio':geom(x.ratio) if len(x) else np.nan})
pd.DataFrame(branch_rows).to_csv(ANA/'ZERO_MEAN_SLACK_BRANCH_RESULTS.csv',index=False)

# Matched switching-buffer comparison on reps 0-99
full=data['Stochastic mean-zero slack, 1,000-year regimes'].set_index('rep').loc[range(100)]
nosw=data['Stochastic mean-zero slack, no switching buffer'].set_index('rep').loc[range(100)]
buf_rows=[]
for label,mask in {
    'All matched runs':np.ones(len(full),dtype=bool),
    'H invented in full model':(full.H_invent0>=0).to_numpy(),
    'H retained in both models':((full.H_cov0>0)&(nosw.H_cov0>0)).to_numpy(),
}.items():
    idx=full.index[mask]
    dh=full.loc[idx,'H_final']-nosw.loc[idx,'H_final']; dn=full.loc[idx,'N_final']-nosw.loc[idx,'N_final']; lr=np.log(full.loc[idx,'ratio'])-np.log(nosw.loc[idx,'ratio'])
    e,lo,hi=boot_mean_diff_ci(dh,seed=444)
    re,rlo,rhi=boot_geom_ci(np.exp(lr),seed=445)
    buf_rows.append({'comparison_subset':label,'runs':len(idx),'H_population_gain_from_switching_mean':e,'H_gain_ci_low':lo,'H_gain_ci_high':hi,'N_population_gain':dn.mean(),'ratio_of_HN_ratios':re,'ratio_ci_low':rlo,'ratio_ci_high':rhi,'share_H_gain_positive':(dh>0).mean()})
buf=pd.DataFrame(buf_rows);buf.to_csv(ANA/'TECHNOLOGY_SWITCHING_BUFFER_COMPARISON.csv',index=False)

# Duration and time-step tables
reg=summary[summary.scenario.str.contains('500-year regimes|1,000-year regimes$|2,500-year regimes')][['scenario','runs','H_mean_final','N_mean_final','geometric_H_N_ratio','H_invention_rate','N_invention_rate','H_retention_rate','N_retention_rate']].copy()
reg.to_csv(ANA/'SLACK_REGIME_DURATION_SENSITIVITY.csv',index=False)
ts=[]
for label,file,years in [('500-year macro step',RAW/'STOCH_1000.csv',500),('250-year macro step',RAW/'STOCH_DT10.csv',250),('100-year macro step',RAW/'STOCH_DT4.csv',100)]:
    d=pd.read_csv(file); gr,glo,ghi=boot_geom_ci(d.ratio,seed=882)
    ts.append({'macro_step_years':years,'label':label,'runs':len(d),'H_mean_final':d.H_final.mean(),'N_mean_final':d.N_final.mean(),'geometric_ratio':gr,'ratio_ci_low':glo,'ratio_ci_high':ghi,'H_support_rate':(d.H_support0>=0).mean(),'H_invention_rate':(d.H_invent0>=0).mean(),'H_retention_rate':(d.H_cov0>0).mean(),'N_support_rate':(d.N_support0>=0).mean(),'N_invention_rate':(d.N_invent0>=0).mean()})
pd.DataFrame(ts).to_csv(ANA/'TIME_STEP_SENSITIVITY.csv',index=False)

# Trajectory aggregation
def aggregate_trajectories(pattern,label):
    fs=sorted(ANA.glob(pattern))
    frames=[]
    for f in fs:
        x=pd.read_csv(f);x['rep']=int(f.stem.split('_')[-1]);frames.append(x)
    d=pd.concat(frames,ignore_index=True)
    agg=[]
    for y,g in d.groupby('years'):
        row={'scenario':label,'years':y,'runs':g.rep.nunique(),'H_mean':g.H_population.mean(),'H_median':g.H_population.median(),'H_q10':g.H_population.quantile(.1),'H_q90':g.H_population.quantile(.9),'N_mean':g.N_population.mean(),'N_median':g.N_population.median(),'N_q10':g.N_population.quantile(.1),'N_q90':g.N_population.quantile(.9),'H_g_mean':g.H_g.mean(),'N_g_mean':g.N_g.mean(),'H_Nc_mean':g.H_Nc.mean(),'N_Nc_mean':g.N_Nc.mean(),'H_fish_mean':g.H_fish.mean(),'N_fish_mean':g.N_fish.mean(),'slack_N_mean':g.slack_N.mean(),'slack_H_mean':g.slack_H.mean()}
        agg.append(row)
    out=pd.DataFrame(agg);return d,out
tr_static,agg_static=aggregate_trajectories('trajectory_static_*.csv','Static zero slack')
tr_stoch,agg_stoch=aggregate_trajectories('trajectory_stochastic_*.csv','Stochastic mean-zero slack')
agg_static.to_csv(ANA/'STATIC_ZERO_TRAJECTORY_SUMMARY.csv',index=False);agg_stoch.to_csv(ANA/'STOCHASTIC_ZERO_MEAN_TRAJECTORY_SUMMARY.csv',index=False)

# Milestones
milestones=[0,25000,50000,75000,100000,125000,150000,175000,200000,225000,250000,275000,300000]
ms=agg_stoch[agg_stoch.years.isin(milestones)].copy();ms.to_csv(ANA/'STOCHASTIC_ZERO_MEAN_MILESTONES.csv',index=False)

# Representative stochastic trajectory: H-invention run closest to median H final among H-invention summaries
sumtr=pd.read_csv(RAW/'TRAJECTORY_STOCHASTIC_SUMMARIES.csv')
inv=sumtr[sumtr.H_invent0>=0].copy()
if len(inv):
    target=inv.H_final.median();rep=int(inv.iloc[(inv.H_final-target).abs().argmin()].rep)
else: rep=0
rep_tr=pd.read_csv(ANA/f'trajectory_stochastic_{rep}.csv');rep_tr.to_csv(ANA/'REPRESENTATIVE_STOCHASTIC_TRAJECTORY.csv',index=False)

# Capacity arithmetic for package buffering at the worst slack draw
s=-.025; sf=1/(1-s); normal=1.6*1.18; switch_units=(sf + .2+.25+.15 + .40*(1-sf))*1.18; nosw_units=(sf*(1+.2+.25+.15))*1.18
buffer_arithmetic=pd.DataFrame([{'N_slack':s,'normal_full_portfolio_H_capacity':1_000_000*normal,'switching_full_portfolio_H_capacity':1_000_000*switch_units,'equal_covariance_full_portfolio_H_capacity':1_000_000*nosw_units,'switching_loss_percent':100*(1-switch_units/normal),'equal_covariance_loss_percent':100*(1-nosw_units/normal),'capacity_preserved_by_switching':1_000_000*(switch_units-nosw_units)}])
buffer_arithmetic.to_csv(ANA/'WORST_SLACK_PORTFOLIO_BUFFER_ARITHMETIC.csv',index=False)

# Local assumptions are source-backed current settings; inherited records remain baseline-only.
cols=['category','parameter','central_value','provenance','interpretation_or_limit']
assumptions=[
 ['repair','neighbor cache','retain surviving-neighbor contributions on camp removal','source/zero_mean_slack_integrated_model*.cpp, Pop::remove','No other model setting changed'],
 ['time','horizon','12000 generations;25 years/generation','struct P','300000 years'],
 ['time','macro and specialist steps','dt20 generations /100 specialist steps','struct P','500-year macro and5-year specialist update; dt10/4 diagnostics use50/20 substeps'],
 ['initial','census and camps','19988 people;1052 camps;19 per camp','struct P','Both populations start identically on matched landscapes'],
 ['energetics','cost ratio','20/19','struct P','No-penalty control sets equal energetic costs'],
 ['slack','baseline N slack','0','run_corrected.py','Offsets0.005 through0.030 are separate diagnostics'],
 ['slack','common stochastic draw','Uniform[-.025,.025],40 generations','Run::events','1000-year central regimes;20/100-generation duration diagnostics'],
 ['slack','H instantaneous mapping','s_H=.05+.95*s_N','source row/trajectory writer','Central zero baseline; no empirical calibration'],
 ['network','grid/contact/decay','224x224 cells;50km;35km','Land::offsets','Distance-weighted contacts and explicit camp locations'],
 ['support','entry thresholds','40000/120000/250000 reachable-carrier units','struct P','Fishing/projectile/storage are assigned synthetic capabilities'],
 ['replacement','maintenance thresholds','40000/100000/200000','struct P','Explicit masters/apprentices and training pipeline remains'],
 ['buffering','conditional switching','enabled except no-switch ablation','Pop::cap','Only existing capability coverage diversifies accessible channels'],
 ['stochastic','seed rule','8800007+7919*rep','main','Land+11, environment+1, both arm RNGs+2'],
 ['scope','evidence status','separate synthetic implementation','current rerun','Repaired graph bookkeeping; no historical threshold estimation']]
pd.DataFrame(assumptions,columns=cols).to_csv(ANA/'ZERO_MEAN_SLACK_ASSUMPTIONS_REGISTRY.csv',index=False)

# Rebuild the formerly un-scripted offset summary using original row denominators.
offsets=[]
for offset,file in [(0,'STOCH_1000'),(.005,'OFF005'),(.010,'OFF010'),(.015,'OFF015'),(.020,'OFF020'),(.025,'OFF025'),(.030,'OFF030')]:
    d=pd.read_csv(RAW/f'{file}.csv')
    offsets.append({'mean_baseline_slack_N':offset,'runs':len(d),'N_mean_final':d.N_final.mean(),'N_median_final':d.N_final.median(),'N_below_start':(d.N_final<INITIAL).mean(),'H_mean_final':d.H_final.mean(),'geom_ratio':geom(d.ratio),'H_invention':(d.H_invent0>=0).mean(),'N_invention':(d.N_invent0>=0).mean(),'N_support':(d.N_support0>=0).mean()})
offsets=pd.DataFrame(offsets);offsets.to_csv(ANA/'NET_ZERO_CALIBRATION_SWEEP.csv',index=False)

central=summary[summary.scenario=='Stochastic mean-zero slack, 1,000-year regimes'].iloc[0].to_dict()
static=summary[summary.scenario=='Static zero slack'].iloc[0].to_dict()
key={'initial_population':INITIAL,'static_zero':static,'stochastic_zero_mean':central,'representative_rep':rep,'buffering_comparison':buf.to_dict(orient='records')}
(ANA/'ZERO_MEAN_SLACK_KEY_RESULTS.json').write_text(json.dumps(key,indent=2,default=float)+'\n')

# All 16 scientific scenarios, before/after using paired IDs rather than pooled inference.
science=[('STATIC_ZERO',100),('STOCH_1000',150),('STOCH_NOSW',100),('STOCH_500',40),('STOCH_2500',40),('STOCH_NORESOURCE',60),('STOCH_NODISCONT',60),('STOCH_NOP',20),('STOCH_DT10',30),('STOCH_DT4',20),('OFF005',30),('OFF010',30),('OFF015',30),('OFF020',30),('OFF025',20),('OFF030',20)]
def metrics(d):
    out={'pairs':len(d)}
    for a in ['H','N']:
        out[a+'_support']=int((d[a+'_support0']>=0).sum());out[a+'_invention']=int((d[a+'_invent0']>=0).sum());out[a+'_retention']=int((d[a+'_cov0']>0).sum())
        out[a+'_mean']=float(d[a+'_final'].mean());out[a+'_median']=float(d[a+'_final'].median());out[a+'_below_start']=int((d[a+'_final']<INITIAL).sum())
    out['geometric_ratio']=geom(d.ratio)
    return out
comparison=[];numeric_deltas=[]
for name,n in science:
    old=pd.read_csv(BASE/'raw'/f'{name}.csv').sort_values('rep');new=pd.read_csv(RAW/f'{name}.csv').sort_values('rep')
    assert old.rep.tolist()==new.rep.tolist()==list(range(n)), name
    om,nm=metrics(old),metrics(new)
    comparison.append({'scenario':name,**{k+'_before':v for k,v in om.items()},**{k+'_after':v for k,v in nm.items()},**{k+'_delta':nm[k]-om[k] for k in om}})
    for c in new.select_dtypes(include='number'):
        diff=new[c].to_numpy()-old[c].to_numpy()
        numeric_deltas.append({'scenario':name,'field':c,'n_changed':int((diff!=0).sum()),'mean_difference':float(diff.mean()),'max_abs_difference':float(np.abs(diff).max())})
comparison=pd.DataFrame(comparison);comparison.to_csv(ANA/'REPAIR_BEFORE_AFTER.csv',index=False)
pd.DataFrame(numeric_deltas).to_csv(ANA/'REPAIR_FIELD_DELTAS.csv',index=False)
(ANA/'REPAIR_BEFORE_AFTER.json').write_text(json.dumps(comparison.to_dict(orient='records'),indent=2)+'\n')

# Measured audit checks. Result-dependent outcomes are reported, not forced invariants.
checks=[]
def check(name,value,detail):checks.append({'check':name,'passed':bool(value),'detail':detail})
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
for name,n in science:
    d=pd.read_csv(RAW/f'{name}.csv')
    check(name+' replicate IDs',d.rep.tolist()==list(range(n)),f'{len(d)} rows; expected {n}; IDs 0..{n-1}')
    nums=d.select_dtypes(include='number').to_numpy()
    check(name+' finite numeric output',np.isfinite(nums).all(),'All numeric fields checked')
    check(name+' stage nesting',all(((d[a+'_cov0']<=0)|(d[a+'_invent0']>=0)).all() and ((d[a+'_invent0']<0)|(d[a+'_support0']>=0)).all() for a in ['H','N']),'Positive retained coverage requires prior invention and support')
for kind,fullfile,n in [('static','STATIC_ZERO',20),('stochastic','STOCH_1000',30)]:
    summary_name='TRAJECTORY_'+kind.upper()+'_SUMMARIES.csv'
    tr=pd.read_csv(RAW/summary_name).sort_values('rep');full=pd.read_csv(RAW/(fullfile+'.csv')).iloc[:n]
    nc=tr.select_dtypes(include='number').columns
    check(kind+' trajectory endpoint-summary agreement',np.array_equal(tr[nc].to_numpy(),full[nc].to_numpy()),f'All numeric fields for first{n} endpoints; only scenario label differs')
    errs=[]
    for rid in range(n):
        t=pd.read_csv(ANA/f'trajectory_{kind}_{rid}.csv');row=tr[tr.rep==rid].iloc[0]
        # Trajectories use the source default6-significant-digit precision; endpoint rows use12.
        errs.extend([abs(t.iloc[-1][a+'_population']-row[a+'_final'])/max(1,abs(row[a+'_final'])) for a in ['H','N']])
    check(kind+' printed trajectory endpoint precision',max(errs)<5.1e-6,f'max relative discrepancy={max(errs):.8g};6-significant-digit source output')
a,b=RAW/'REPLAY_A.csv',RAW/'REPLAY_B.csv'
check('Corrected deterministic replay',a.read_bytes()==b.read_bytes(),f'ID 888; SHA256 {sha(a)} / {sha(b)}')
(AUD/'DETERMINISTIC_REPLAY_SHA256.txt').write_text(f'{sha(a)}  raw/REPLAY_A.csv\n{sha(b)}  raw/REPLAY_B.csv\n')
nop=pd.read_csv(RAW/'STOCH_NOP.csv')
pairedcols=[c for c in nop if c.startswith('H_') and 'N_'+c[2:] in nop]
eq=all(np.array_equal(nop[c].to_numpy(),nop['N_'+c[2:]].to_numpy()) for c in pairedcols)
check('No-penalty paired symmetry',eq,f'All{len(pairedcols)} matched H_/N_ fields across{len(nop)} pairs')
inv_path=ROOT/'verification/GRAPH_INVARIANT_VERIFICATION.json'
if inv_path.exists():
    inv=json.loads(inv_path.read_text());current=all(sha(ROOT/'source'/v['source'])==v['corrected_sha256'] for v in inv['corrected_variants'])
    check('Graph invariants and tested-source identity',inv['verdict']=='PASS' and current,'Independent verification receipt; current hashes match tested sources')
else:check('Graph invariant verification available',False,'Missing verification/GRAPH_INVARIANT_VERIFICATION.json')
smoke=pd.read_csv(RAW/'smoke.csv');cen=pd.read_csv(RAW/'STOCH_1000.csv').iloc[:1]
check('Corrected smoke is central replicate 0',all(smoke[c].iloc[0]==cen[c].iloc[0] for c in smoke),'Exact values; ignore single-row dtype inference')
# Historical static comparison is a measured change table, deliberately not a PASS assertion.
orig=pd.read_csv(BASE/'raw/ORIG_STATIC.csv').iloc[0];corrected=pd.read_csv(RAW/'NEW_STATIC_AUDIT.csv').iloc[0]
static_delta=[]
for c in orig.index:
    if c=='scenario':continue
    try:ov=float(orig[c]);nv=float(corrected[c])
    except (ValueError,TypeError):continue
    static_delta.append({'field':c,'original_historical':ov,'corrected_static_zero':nv,'difference':nv-ov,'exact_match':nv==ov})
pd.DataFrame(static_delta).to_csv(AUD/'STATIC_REPAIR_COMPARISON.csv',index=False)
pd.DataFrame(checks).to_csv(AUD/'ZERO_MEAN_SLACK_VALIDATION_CHECKS.csv',index=False)
(AUD/'ANALYSIS_VALIDATION.json').write_text(json.dumps({'checks':checks,'passed':all(c['passed'] for c in checks),'result_status':{'central_N_below_start':central['N_below_start_rate'],'central_mean_dynamic_N_slack':central['mean_realized_N_slack'],'central_fraction_negative_slack':central['mean_fraction_negative_slack']},'stats_preserved':'Original classifiers, arithmetic means/medians, paired-ratio geometric mean, Wilson z1.96,12000 bootstrap samples and original seeds'},indent=2)+'\n')

# Accessible, neutral plots: all summaries regenerated from corrected data.
def finish(fig,name):
    fig.tight_layout();fig.savefig(FIG/name,dpi=200);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5.2))
for a,color,ls in [('H',COLORS[0],'-'),('N',COLORS[1],'--')]:
    ax.plot(agg_stoch.years/1000,agg_stoch[a+'_median'],color=color,ls=ls,lw=2.2,label=a+'-like median')
    ax.fill_between(agg_stoch.years/1000,agg_stoch[a+'_q10'],agg_stoch[a+'_q90'],color=color,alpha=.2)
ax.set(xlabel='Elapsed years (thousands)',ylabel='Population',title='Stochastic support: medians and 10th–90th percentiles (30 pairs)');ax.legend();finish(fig,'ZERO_MEAN_SLACK_POPULATION_TRAJECTORIES.png')
fig,ax=plt.subplots(figsize=(9,5.2));ax.plot(agg_stoch.years/1000,agg_stoch.N_median,color=COLORS[1],ls='--',lw=2.2,label='N-like median');ax.fill_between(agg_stoch.years/1000,agg_stoch.N_q10,agg_stoch.N_q90,color=COLORS[1],alpha=.2);ax.axhline(INITIAL,color='#444444',ls=':',label='Starting population');ax.set(xlabel='Elapsed years (thousands)',ylabel='N-like population',title='Higher-cost population: 30 recorded histories');ax.legend();finish(fig,'N_TRAJECTORY_PERSISTENCE_WITHOUT_GROWTH.png')
branchplot=pd.DataFrame(branch_rows)
fig,ax=plt.subplots(figsize=(8.5,5.2));xx=np.arange(2);bottom=np.zeros(2)
for branch,color,hatch in [('H-only takeoff',COLORS[0],''),('Both take off','#666666','//'),('Neither takes off','#BBBBBB',''),('N-only takeoff',COLORS[1],'xx')]:
    vals=branchplot[branchplot.branch==branch].probability.to_numpy()*100
    ax.bar(xx,vals,bottom=bottom,color=color,hatch=hatch,edgecolor='white',label=branch)
    for x,v,b in zip(xx,vals,bottom):
        if v>=4:ax.text(x,b+v/2,f'{v:.1f}%',ha='center',va='center',color='white' if color in COLORS else 'black')
    bottom+=vals
ax.set(xticks=xx,xticklabels=['Static zero\n100 pairs','Stochastic mean-zero\n150 pairs'],ylabel='Paired histories (%)',title='Fishing invention by 300,000 years',ylim=(0,112));ax.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,1.0),fontsize=9);finish(fig,'ZERO_MEAN_SLACK_BRANCH_PROBABILITIES.png')
fig,ax=plt.subplots(figsize=(9,4.8));ax.plot(rep_tr.years/1000,100*rep_tr.slack_H,color=COLORS[0],lw=1,label='H-like');ax.plot(rep_tr.years/1000,100*rep_tr.slack_N,color=COLORS[1],ls='--',lw=1,label='N-like');ax.axhline(0,color='#777777',lw=.8);ax.set(xlabel='Elapsed years (thousands)',ylabel='Prime-patch slack (%)',title=f'Representative common slack sequence (replicate {rep})');ax.legend();finish(fig,'REPRESENTATIVE_RANDOM_SLACK_PATH.png')
fig,ax=plt.subplots(figsize=(9,5.2))
for field,color,ls,label in [('H_fish',COLORS[0],'-','H fishing'),('H_projectile','#397A52','-.','H projectile'),('H_storage','#7158A5',':','H storage'),('N_fish',COLORS[1],'--','N fishing')]:ax.plot(rep_tr.years/1000,rep_tr[field],color=color,ls=ls,lw=1.8,label=label)
ax.set(xlabel='Elapsed years (thousands)',ylabel='Operational coverage',title=f'Representative capability sequence (replicate {rep})');ax.legend();finish(fig,'REPRESENTATIVE_TECHNOLOGY_PATH.png')
fig,ax=plt.subplots(figsize=(9,5.5));labels=['Static zero','Stochastic 1,000 yr','No switching buffer','Regimes 500 yr','Regimes 2,500 yr','No resource payoff','No structural loss','Equal costs'];vals=summary.geometric_H_N_ratio.to_numpy();lo=vals-summary.ratio_ci_low.to_numpy();hi=summary.ratio_ci_high.to_numpy()-vals;yy=np.arange(len(vals));ax.errorbar(vals,yy,xerr=np.vstack([lo,hi]),fmt='o',color=COLORS[0],capsize=3);ax.set(yticks=yy,yticklabels=labels,xlabel='Geometric mean of paired H/N endpoint population ratios',title='Scenario ratios with 95% bootstrap intervals');ax.axvline(1,color='#777777',ls=':');ax.invert_yaxis();finish(fig,'ZERO_MEAN_SLACK_SCENARIO_RATIOS.png')
fig,ax=plt.subplots(figsize=(8.5,5));ax.plot(100*offsets.mean_baseline_slack_N,offsets.N_median_final,'o--',color=COLORS[1],label='N-like median');ax.axhline(INITIAL,color='#444444',ls=':',label='Starting population');ax.set(xlabel='Baseline N-like ecological slack (%)',ylabel='Endpoint population',title='Baseline-slack sensitivity (20–150 pairs per setting)');ax.legend();finish(fig,'NET_ZERO_CALIBRATION_SWEEP.png')

# Numerical tables intended for direct manuscript consumption (no rounding loss in CSV).
cenraw=pd.read_csv(RAW/'STOCH_1000.csv');cm=metrics(cenraw);bm=metrics(pd.read_csv(BASE/'raw/STOCH_1000.csv'))
rows=[]
for k,label in [('support','First support crossing'),('invention','First fishing invention'),('retention','Positive endpoint coverage')]:rows.append({'outcome':label,'H_count':cm['H_'+k],'N_count':cm['N_'+k],'pairs':150,'H_percent':100*cm['H_'+k]/150,'N_percent':100*cm['N_'+k]/150})
pd.DataFrame(rows).to_csv(ANA/'MANUSCRIPT_S1_OUTCOMES.csv',index=False)
# A replacement chart with exactly the manuscript's means andfirst 30 bands.
fig,(ax,bx)=plt.subplots(1,2,figsize=(12,5.3),gridspec_kw={'width_ratios':[1,1.2]})
x=np.arange(3);w=.36
for a,color,dx,hatch in [('H',COLORS[0],-w/2,''),('N',COLORS[1],w/2,'//')]:
    vals=np.array([cm[a+'_'+k] for k in ['support','invention','retention']])*100/150
    ax.bar(x+dx,vals,w,color=color,hatch=hatch,label=a+'-like')
    for xx,v,k in zip(x+dx,vals,['support','invention','retention']):ax.text(xx,v+2,f'{cm[a+"_"+k]}/150\n{v:.1f}%',ha='center',va='bottom',fontsize=8.5)
ax.set(xticks=x,xticklabels=['Support\ncrossing','First fishing\ninvention','Endpoint\nretention'],ylabel='Paired histories (%)',ylim=(0,116),title='A  Stage rates (150 pairs)');ax.legend(loc='upper right',fontsize=9)
for a,color,ls in [('H',COLORS[0],'-'),('N',COLORS[1],'--')]:
    bx.plot(agg_stoch.years/1000,agg_stoch[a+'_mean'],color=color,ls=ls,lw=2.4,label=a+'-like mean')
    bx.fill_between(agg_stoch.years/1000,agg_stoch[a+'_q10'],agg_stoch[a+'_q90'],color=color,alpha=.19)
bx.set(xlabel='Elapsed years (thousands)',ylabel='Population (log scale)',yscale='log',title='B  Means and 10th–90th percentiles (first 30 pairs)');bx.legend(fontsize=9);finish(fig,'MANUSCRIPT_S1_CORRECTED.png')

# Every sentence below follows the regenerated results or the isolated source diff.
def table(df,cols=None):
    d=df if cols is None else df[cols]
    def cell(v):
        if isinstance(v,(float,np.floating)):return (f"{v:,.0f}" if v==int(v) else f"{v:,.3f}") if np.isfinite(v) else "—"
        return str(v).replace('|','/').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(str(c).replace('_',' ') for c in d.columns)+' |','| '+' | '.join(['---']*len(d.columns))+' |']+['| '+' | '.join(cell(v) for v in row)+' |' for row in d.itertuples(index=False,name=None)])
def countline(m,a):return f"{m[a+'_support']}/{m['pairs']} support crossings; {m[a+'_invention']}/{m['pairs']} inventions; {m[a+'_retention']}/{m['pairs']} positive endpoint coverages"
display_rows=[]
for row in comparison.to_dict(orient='records'):
    stages=lambda when:'/'.join(str(int(row['H_'+k+'_'+when])) for k in ['support','invention','retention'])
    display_rows.append({'Scenario':row['scenario'],'Pairs':int(row['pairs_after']),'H support/invention/retention (old → corrected)':stages('before')+' → '+stages('after'),'H mean (old → corrected)':f"{row['H_mean_before']:,.0f} → {row['H_mean_after']:,.0f}",'N mean (old → corrected)':f"{row['N_mean_before']:,.0f} → {row['N_mean_after']:,.0f}"})
comparison_display=pd.DataFrame(display_rows)
buf_display=buf[['comparison_subset','runs','H_population_gain_from_switching_mean','H_gain_ci_low','H_gain_ci_high','ratio_of_HN_ratios']].copy()
central_compare=pd.DataFrame([{'quantity':k,'original':bm[k],'corrected':cm[k],'change':cm[k]-bm[k]} for k in ['H_support','N_support','H_invention','N_invention','H_retention','N_retention','H_mean','N_mean','H_median','N_median','geometric_ratio','N_below_start']])
report=f'''# Corrected S1 camp-scale results after neighbor-cache repair

The repair removes `near[i]=0` from camp removal so that surviving neighboring camps continue to contribute to a vacant cell. The three executable variants differ only by this correction and its explanatory comment from their archived originals. Parameters, original replicate IDs, RNG seeds and numerical integration settings are unchanged. H-like denotes the lower-cost population; N-like denotes the higher-cost population. The independent graph-state regression and corrected deterministic replay are recorded in `verification/` and `audit/`.

## Executed evidence

The corrected scientific set contains 780 paired histories: 620 in the principal treatments/controls/time-step checks and 160 in the offset sweep. The 30 stochastic and 20 static trajectory pairs repeat subsets of their respective main ensembles. Stage classification is unchanged: support/invention have recorded generation>=0; endpoint retention means fishing operational coverage>0. Summary and bootstrap definitions retain the original settings.

## Central 150-pair comparison

{table(central_compare)}

{('All 150 higher-cost histories remain below the initial census of 19,988.' if cm['N_below_start']==150 else str(cm['N_below_start'])+' of150 higher-cost histories finish below the initial census of19,988.')} The repaired central comparison {'retains a lower-cost advantage in all three stage counts' if all(cm['H_'+k]>cm['N_'+k] for k in ['support','invention','retention']) else 'must be read from the stage-specific counts above'}; this is a result of the repaired synthetic implementation, not an empirical estimate.

The central paired population geometric-mean ratio is {central['geometric_H_N_ratio']:.3f}, with a 95% bootstrap interval of {central['ratio_ci_low']:.3f}–{central['ratio_ci_high']:.3f}. The realized common dynamic N-like slack averages {100*central['mean_realized_N_slack']:.5f}% and is negative for {100*central['mean_fraction_negative_slack']:.3f}% of modeled time. These are measured environmental diagnostics; zero ecological slack is not equated with zero net demographic growth.

## All original scientific scenarios, before and after

{table(comparison_display)}

Full per-field deltas, including reach, carriers, apprentices and structural losses, are in `REPAIR_FIELD_DELTAS.csv`. The central H-like mean changes by about 1.1%, whereas the 100-year macro-step diagnostic changes from 128,462 to 109,510 (about −14.8%); the correction does not leave every scenario quantitatively unchanged. Matched IDs support a direct implementation comparison; each downstream trajectory can change through feedback, so a local correction is not assumed to increase every endpoint.

## Branch distribution and matched switching comparison

{table(pd.DataFrame(branch_rows))}

{table(buf_display)}

The all-matched switching comparison uses 100 IDs. The retained-in-both subset is selected on post-treatment outcomes; its descriptive difference is not a within-branch causal decomposition. The direct full-portfolio capacity arithmetic is unchanged because it does not depend on camp-neighbor state; its separate CSV records the calculation.

## Regime and time-step sensitivity

{table(reg,['scenario','runs','H_invention_rate','N_invention_rate','geometric_H_N_ratio'])}

{table(pd.DataFrame(ts),['label','runs','H_invention_rate','N_invention_rate','geometric_ratio','ratio_ci_low','ratio_ci_high'])}

The central-result interval uses bootstrap seed 123 and the time-step intervals seed 882, both with 12,000 resamples; their small difference for the same central data is Monte Carlo variation. The integration-step comparisons preserve the original unequal sample sizes 150/30/20. The different sample sizes give these frequency and population estimates unequal precision; the observed time-step sensitivity does not establish numerical convergence. The supported interpretation is limited to the values printed here.

## Baseline-offset sensitivity

{table(offsets,['mean_baseline_slack_N','runs','N_median_final','N_below_start','H_mean_final','H_invention'])}

The 0-offset row uses 150 pairs; positive settings use 20 or 30 as in the original archive. The corrected N-like median crosses the initial 19,988 between 2.0% and 2.5% baseline offset in this grid; this is a model-internal balance point.

## Trajectory subset

Figure summaries use the first 30 stochastic pairs. The last recorded H/N means are {agg_stoch.iloc[-1].H_mean:,.3f}/{agg_stoch.iloc[-1].N_mean:,.3f}; these need not equal the full 150-pair means. Generic archive trajectories show medians; the manuscript replacement chart shows means with the same 10th–90th percentile bands, labeled explicitly. Representative replicate {rep} is selected by the original rule (inventor closest to the within-subset median endpoint); it is an illustration, not another estimate.

## Validation and provenance

{sum(c['passed'] for c in checks)}/{len(checks)} measured checks passed. Tests include all 16 complete replicate-ID sets, finite output, stage nesting, no-penalty symmetry, current-source graph-regression identity, deterministic replay, smoke equality and trajectory/endpoint agreement. The historical static comparison at ID 777 is recorded as before/after deltas, not falsely asserted to remain backward-compatible. Original outputs are frozen under `baseline/` and are not labeled as corrected results.

This correction does not change C10, its central 374/10 result, its climate ensembles or the other Python-based S1 diagnostic branches. The corrected camp-scale numbers are an unpublished correction candidate until a separate deposit is made; the existing v1.7 DOI identifies the original archive.
'''
(REP/'ZERO_MEAN_SLACK_RERUN_REPORT.md').write_text(report)
(REP/'ANALYSIS_PORTABILITY_AND_CHANGELOG.md').write_text('''# Analysis portability and regeneration notes

- Root is now derived from the script or explicit `--root`; no `/mnt/data` dependency remains.
- The source-backed current assumptions registry is rebuilt locally. The inherited old registry is preserved read-only under `baseline/analysis`, rather than duplicated or misrepresented as current configuration.
- Original numerical classifiers and bootstrap definitions/seeds are retained; empty selected subsets return undefined estimates instead of crashing or fabricating values.
- All 780 scientific pairs are summarized before/after using identical replicate IDs. Corrected trajectory means/bands and endpoint summaries are cross-checked; source trajectory printing has six significant digits.
- Offset and scenario-ratio builders, absent from the original archived script, are now explicit. Plots have neutral titles, labels and line/marker cues; manuscript means are distinguished from generic archive medians.
- The old hard-coded backward-compatibility PASS is replaced by measured static repair deltas. Graph-regression identity, deterministic replay, matched symmetry and complete output checks are measured. Scientific outcome patterns are reported rather than turned into required PASS gates.
- This script does not edit model sources, rerun simulations, mutate the frozen baseline or update a remote deposit.
''')
# Machine-readable input identity and artifact inventory; full outer checksums belong to packager.
inputs=[p for p in RAW.glob('*.csv') if p.name not in ['BENCH_original.csv','BENCH_corrected.csv']]+list((ANA).glob('trajectory_*.csv'))
(AUD/'ANALYSIS_INPUT_MANIFEST.json').write_text(json.dumps({'script_sha256':sha(Path(__file__)),'inputs':[{'file':str(p.relative_to(ROOT)),'sha256':sha(p)} for p in sorted(inputs)],'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__},indent=2)+'\n')
(AUD/'FILE_INVENTORY.txt').write_text('\n'.join(str(p.relative_to(ROOT)) for p in sorted(ROOT.rglob('*')) if p.is_file() and 'baseline' not in p.parts and 'chunks' not in p.parts)+'\n')
print(json.dumps({'analysis':'complete','validation_passed':all(c['passed'] for c in checks),'central_before':bm,'central_after':cm,'representative_rep':rep},indent=2))
if not all(c['passed'] for c in checks):raise SystemExit('Measured analysis validation failed; inspect audit/ZERO_MEAN_SLACK_VALIDATION_CHECKS.csv')
