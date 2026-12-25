"""All panels use frozen records. Run from any directory with Python 3.12."""
import os, csv
from display import ROOT, read, summary, example
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import FancyBboxPatch

os.environ['SOURCE_DATE_EPOCH']='1798156800'
ink,blue,teal,orange,gray,pale='#172e48','#2459a3','#007969','#b54916','#56677b','#eaf1f6'
plt.rcParams.update({'font.size':9,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':gray,
    'axes.spines.top':False,'axes.spines.right':False,'xtick.color':gray,'ytick.color':gray,
    'pdf.fonttype':42,'svg.hashsalt':'AuctionLens','font.family':'DejaVu Sans','svg.fonttype':'path',
    'axes.axisbelow':True,'axes.labelsize':9,'axes.spines.left':False,'axes.linewidth':.65})
dest=ROOT/'figures'
dest.mkdir(exist_ok=True)
d=read()
stats=summary()
r=d['rows']
ok=[i for i in r if i['approved']]
w=example(ok)
index=[]
def chart(h=2.55,grid='x'):
    fig,ax=plt.subplots(figsize=(6.32,h),layout='constrained')
    ax.grid(axis=grid,color='#dfe6ed',lw=.68)
    ax.tick_params(length=0,pad=5)
    return ax
def save(slug,cap,src):
    name=f'{len(index)+1:02}-{slug}'
    for ext in ['pdf','svg','png']:
        plt.savefig(dest/(name+'.'+ext),dpi=360,metadata={'Creator':'AuctionLens'})
    plt.close()
    index.append([name,cap,src])

ax=chart(1.68)
ax.axis('off')
ax.set(xlim=(-.58,4.58),ylim=(-1,1))
ax.plot([0,4],[0,0],color=gray,lw=1.2)
for j,(label,key) in enumerate(zip(['Proxy\nhistory','Error\nhistory','Result and\nforecast','Issue and\nsettlement','Simulated\ndisclosure'],['max_label','last_error','auction','issue','release'])):
    c=teal if j<2 else (orange if j==4 else blue)
    ax.scatter(j,0,s=70,color=c,zorder=4)
    ax.text(j,.23,label,ha='center',va='bottom',weight='bold',color=c)
    ax.text(j,-.26,w[key],ha='center',va='top',size=8)
ax.text(2,-.93,'Calendar dates  /  sequence shown at equal spacing',ha='center',color=gray,size=8)
save('timeline','Information available for the largest approved Q1 loss. History dates are the latest simulated releases used by the respective models.','rows • worst approved Q1')
ax=chart(2.12)
ax.axis('off')
ax.set(xlim=(-.55,2.55),ylim=(-.48,1.48))
def box(x,y,head,note,c):
    ax.add_patch(FancyBboxPatch((x-.44,y-.34),.88,.68,boxstyle='round,pad=.012,rounding_size=.03',fc=pale,ec='none'))
    ax.text(x,y+.10,head,ha='center',va='center',weight='bold',color=c)
    ax.text(x,y-.13,note,ha='center',va='center',size=8)
def arrow(a,b):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',lw=1,color=gray))
for j,(a,b) in enumerate([('Result','Current awards'),('Rolling OLS','36 released pairs'),('Save forecasts','Proxy, Q0 and Q1'),('Disclosure','Issue + 60 days'),('Reconcile','Check totals'),('Grade if approved','Absolute miss > 5 pp')]):
    box(j if j<3 else 5-j,int(j<3),a,b,blue if j<3 else teal)
for j in range(2):
    arrow((j+.43,1),(j+.57,1))
    arrow((j+.57,0),(j+.43,0))
arrow((2,.67),(2,.33))
save('design','Two clocks govern issuance and grading. A graded error can enter subsequent histories only after its release day.','design • release and threshold rules')
ax=chart(2.05)
ax.axis('off')
ax.set(xlim=(-.55,2.55),ylim=(-.48,1.48))
for j,(a,b) in enumerate([(d['records'],'Historical records'),(stats['issued'],'Test forecasts'),(len(ok),'Approved pairs'),(d['records']-len(r),'Earlier records'),(len(r)-len(ok),'Gross exclusions'),(stats['primary']['events'],'Large errors')]):
    box(j%3,int(j<3),f'{a:,}',b,orange if j==4 else (teal if j in [2,5] else blue))
for j in range(2):arrow((j+.43,1),(j+.57,1))
for j in range(3):arrow((j,.67),(j,.33))
save('sample','Auction counts. The lower row shows the earlier history, excluded cases and failures within the approved test sample.','records, funnel.total, rows')
months=[int(t['scored']) for t in d['funnel'] if t['axis']=='month']
ax=chart(2.22)
ax.grid(False)
mat=np.array(months).reshape(4,12)
ax.pcolormesh(np.arange(13)-.5,np.arange(5)-.5,mat,vmin=0,vmax=6,cmap='Blues')
ax.invert_yaxis()
ax.set_xticks(range(12),'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())
ax.set_yticks(range(4),range(2022,2026))
ax.set_xlabel('Auction month   /   approved forecasts out of six')
for (i,j),n in np.ndenumerate(mat):ax.text(j,i,str(n),ha='center',va='center',color='white' if n>=4 else ink)
save('coverage','Reconciled auctions by calendar month. The three zero cells remain in the paired resampling calendar.','funnel.month')
main=stats['primary']
ax=chart(2.16)
labels=['Shrinkage','Q0','Q1','Pooled']
for j,k in enumerate(['shrink','q0','q1','pool']):
    ax.scatter(main[k],3-j,s=50,c=[teal,blue,orange,gray][j])
    ax.text(main[k]+.00032,3-j,f'{main[k]:.6f}',va='center')
ax.set(xlim=(.212,.2248),ylim=(-.45,3.45),xlabel='Mean Brier loss   /   lower is better')
ax.set_yticks(range(4),labels[::-1])
save('loss','Probability loss on the same approved auctions. The dot scale expands the range to show small differences.','rows, headline, risks')
ax=chart(1.87)
ax.axvline(0,ls=':',lw=1.2,color=gray)
for y,k,c in [(1,'3',blue),(0,'6',teal)]:
    lo,hi=main['low'+k],main['high'+k]
    ax.errorbar(main['gain'],y,xerr=[[main['gain']-lo],[hi-main['gain']]],fmt='o',color=c,capsize=5,lw=1.7)
ax.set(ylim=(-.52,1.52),xlim=(-.0045,.00155),xlabel='Paired Brier gain   /   negative favors Q0')
ax.set_yticks([0,1],['6 months','3 months'])
save('intervals','Paired 95% percentile intervals conditional on saved forecasts. Three-month blocks were primary and six months a sensitivity.','rows, headline')
ax=chart(2.7,'both')
ax.plot([0,1],[0,1],ls='--',color=gray,lw=1)
for t in d['calibration']:
    if t['model']!='q1' or t['n']=='0':continue
    x,y,lo,hi=[float(t[k]) for k in ('pred','observed','low','high')]
    ax.errorbar(x,y,yerr=[[y-lo],[hi-y]],color=blue if t['n']!='2' else orange,fmt='o',capsize=3)
    ax.text(x+.022,y-(.108 if t['n']=='54' else .018),'n = '+t['n'],va='center',size=8,bbox=dict(facecolor='white',alpha=.88,edgecolor='none',pad=.35))
ax.set(xlim=(0,1),ylim=(0,1.06),xlabel='Mean Q1 probability',ylabel='Observed failure frequency')
for a in (ax.xaxis,ax.yaxis):a.set_major_formatter(PercentFormatter(1))
save('calibration','Occupied Q1 bins with three-month block limits and the identity line. The highest bin has two observations and no useful interval.','calibration • Q1')
ax=chart(2.82,'y')
for name,lab,c,style in [('q0','Q0',blue,'o-'),('q1','Q1',orange,'s-'),('shrink','Shrinkage',teal,'^-'),('random expectation','Random',gray,'--')]:
    vals=[v for v in d['deferral'] if v['model']==name and v['rule']=='ex post']
    ax.plot([float(v['target'])*100 for v in vals],[float(v['mae']) for v in vals],style,label=lab,color=c,ms=4)
ax.legend(loc='upper left',ncol=4,frameon=False,fontsize=8)
ax.set(ylim=(min(float(v['mae']) for v in d['deferral'])-.1,4.55),xlabel='Target retained share (%)',ylabel='Retained OLS MAE (pp)')
save('retention','Retained error at matched ex-post ranks. The horizontal reference is random deferral in expectation. Ranks require future scores.','deferral • ex post')
ax=chart(2.4,'y')
for j,(k,label,c) in enumerate([('base','Ridge controls',blue),('outside','Ridge plus n',orange)]):
    vals=[float(next(x['mae'] for x in d[table] if x['method']==k)) for table in ('vpoint','point')]
    ax.plot([0,1],vals,marker=['o','s'][j],color=c)
    for x,v in enumerate(vals):
        ax.text(x+(.04 if x else -.04),v,f'{v:.3f}',ha='left' if x else 'right',va='center',color=c)
    ax.text(1.27,vals[1],label,va='center',color=c)
ax.set(xlim=(-.35,1.91),ylim=(3.25,4.28),ylabel='Point MAE (pp)')
ax.set_xticks([0,1],['Validation','Historical test'])
save('reversal','Exploratory ridge comparison. The validation ordering reverses on the historical test. Samples differ across periods.','vpoint, point')
ax=chart(2.34,'y')
terms=[a for a in d['funnel'] if a['axis']=='term']
for j,a in enumerate(terms):
    v=int(a['gross'])/int(a['issued'])
    ax.bar(j,100*v,color=blue,width=.62)
    ax.text(j,100*v+3,a['gross']+'/'+a['issued'],ha='center')
ax.set(ylim=(0,86),xlabel='Original term (years)',ylabel='Excluded (%)')
ax.set_xticks(range(6),[a['group'] for a in terms])
save('maturity','Reconciliation losses by original term. Counts above the bars give exclusions over issued forecasts.','funnel.term')
ax=chart(1.77)
for y,k in enumerate(('other','alert')):
    v=stats['post_test'][k]
    ax.barh(y,v['excluded_pct'],color=[gray,orange][y],height=.5)
    ax.text(v['excluded_pct']+1.6,y,f"{v['excluded_pct']:.1f}%  ({v['excluded']}/{v['issued']})",va='center')
ax.set(xlim=(0,80),xlabel='Share excluded from scoring (%)')
ax.set_yticks([0,1],['No alert','Q1 alert'])
save('selection','Post-test diagnostic. Alert precision covers approved outcomes only. Excluded outcomes remain provisional.','rows • post-test Q1 selection')
ax=chart(1.98)
ax.axvspan(w['p']-5,w['p']+5,color=pale)
for y,k in enumerate(('y','p')):
    ax.scatter(w[k],y,c=[orange,blue][y],s=51)
    ax.text(w[k]+.45,y,f'{w[k]:.2f}%',va='center')
ax.set(xlim=(0,28),ylim=(-.48,1.48),xlabel='Adjusted foreign share of public awards (%)')
ax.set_yticks([0,1],['Disclosure','OLS proxy'])
save('failure','Largest approved Q1 loss. Shading spans five points on either side of the proxy. The outcome falls outside that band.','rows • worst approved Q1')
with (dest/'sources.csv').open('w',newline='',encoding='utf8') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['figure','caption','frozen.json source or protocol'])
    writer.writerows(index)
