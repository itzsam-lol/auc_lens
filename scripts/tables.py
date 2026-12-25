from display import ROOT, read, summary

d = read()
v = summary()
dest=ROOT/'paper/tables'
dest.mkdir(parents=True,exist_ok=True)
def table(k,title,head,rows):
    placement='H' if k in ('paths','validation','selection') else '!htbp'
    lines=[r'\begin{table}['+placement+']',r'\centering\small',r'\caption{'+title+r'}\label{tab:'+k+'}',
           r'\begin{tabular}{@{}l'+'r'*(len(head)-1)+r'@{}}',r'\toprule']
    if k=='selection':
        lines.insert(2,r'\setlength{\tabcolsep}{4pt}')
    for i,r in enumerate([head]+rows):
        assert len(r)==len(head)
        lines.append(' & '.join(map(str,r))+r' \\')
        if i==0:lines.append(r'\midrule')
    lines += [r'\bottomrule',r'\end{tabular}',r'\end{table}']
    (dest/(k+'.tex')).write_bytes(('\n'.join(lines)+'\n').encode())
def num(x,n=6):
    return '$'+f'{float(x):.{n}f}'+'$'
def pct(x):return num(100*float(x),1)
models={'q0':'Q0 controls','q1':'Q1 plus $n$','shrink':'Shrunk term rate','pool':'Pooled rate'}
point={'median':'Trailing median','p':'Rolling OLS','base':'Ridge controls','outside':'Ridge plus $n$','route':'Ridge plus $n,r$','clipped':'Clipped OLS'}
table('risk','Probability forecasts on approved auctions. Skill uses pooled Brier loss as the denominator. AP denotes average precision.',['Warning','Brier','Skill (\\%)','Mean risk (\\%)','AP'],[[models[a['model']],num(a['brier']),pct(a['skill_vs_pool']),pct(a['mean_q']),num(a['ap'],4)] for a in d['risks']])
table('coverage','Attrition and descriptive paired Brier gains by year and original maturity. A positive gain favors Q1.',['Group','Issued','Excluded','Approved','Failures','Gain'],[[a['group']+(' years' if a['axis']=='term' else ''),a['issued'],a['gross'],a['scored'],a['failures'],num(a['gain'])] for a in d['funnel'] if a['axis'] in ('term','year')])
table('point','Exploratory estimates. MAE and signed bias are in percentage points. Dollars are mean absolute differences in billions. The last columns count absolute misses above each threshold.',['Estimate','MAE','Bias','USD bn','$>3$','$>5$','$>7.5$'],[[point[a['method']],num(a['mae'],3),num(a['bias'],3),num(float(a['mean_absolute_usd'])/1e9,3),a['gt3'],a['gt5'],a['gt7_5']] for a in d['point']])
paths={'primary':'60 days','short':'45 days','long':'90 days','biweekly':'15 days','immediate':'Issue day','competitive':'Competitive shares','marketed':'Marketed term','no_gross':'No gross limit'}
data=[]
for k,label in paths.items():
    a=next(t for t in d['sensitivity'] if t['scenario']==k and t['group']=='full')
    b=next(t for t in d['shifts'] if t['scenario']==k)
    data.append([label,a['n'],a['events'],num(a['gain']),b['changed_ols'],b['changed_risk'],b['flipped']])
table('paths','Prespecified paths. Last three columns count changed OLS histories, changed warning histories and changed failure labels on the original approved set.',['Path','Pairs','Failures','Gain','OLS','Risk','Flips'],data)
table('selection','Post-test diagnostic of Q1 decisions. Approved misses count large errors on reconciled auctions. Provisional misses count apparent large errors among exclusions and do not enter primary scores.',['Decision','Issued','Approved','Excluded','Approved misses','Provisional misses'],[[m]+[t[j] for j in ['issued','approved','excluded','hits','provisional']] for m,t in zip(['Alert','No alert'],v['post_test'].values())])
table('validation','Chronological validation on released pairs. The shared inverse penalty minimized Q0 loss.',['Inverse penalty','Pairs','Q0 Brier','Q1 Brier'],[[a['C'],a['n'],num(a['q0']),num(a['q1'])] for a in d['trials'] if a['year']=='all'])
table('policy','Fixed decision rules on approved auctions. Coverage, OLS MAE and failure frequency describe retained estimates. Hits are alerted failures.',['Rule','Alerts','Hits','Kept (\\%)','MAE (pp)','Failures (\\%)'],[[models[a['model']],a['deferred'],next(t['true_alerts'] for t in d['risks'] if t['model']==a['model']),pct(a['retention']),num(a['mae'],3),pct(a['failure_rate'])] for a in d['deferral'] if a['rule'].startswith('frozen')])
table('interval','Paired Brier gain and conditional 95\\% limits. The early cutoff uses simulated releases strictly before 2026.',['Sample','Pairs','Failures','Gain','3 months','6 months'],[[label,a['n'],a['events'],num(a['gain'])]+['['+num(a['low'+k])+', '+num(a['high'+k])+']' for k in ['3','6']] for label,a in zip(['Main','Early'],d['headline'])])
