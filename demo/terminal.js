'use strict';
const byId=id=>document.getElementById(id);
const {now,later,cutoffs,audit,risks,calibration,deferral}=research;
const labels={q0:'Q0 · Controls',q1:'Q1 · Plus nondealer share',pool:'Pooled rate',shrink:'Shrunk term rate','random expectation':'Random'};
const colors=['#2154aa','#008577','#7b8fa8'];
const percent=(n,d=2)=>(100*n).toFixed(d)+'%';
const pp=n=>n.toFixed(2)+' pp';
const date=s=>new Date(s+'T00:00:00Z').toLocaleDateString('en-US',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'});
const year=byId('year'),term=byId('term'),pick=byId('pick'),target=byId('target');
const option=(select,label,id)=>select.add(new Option(label,id));
const records=now.map((r,i)=>({...r,i}));
const tabulate=(head,body)=>'<table><thead><tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+body.map(row=>'<tr>'+row.map(t=>'<td>'+t+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
const stats=values=>'<div class="stats">'+values.map(([k,v])=>'<span>'+k+'<b>'+v+'</b></span>').join('')+'</div>';
function go(page){
  document.querySelectorAll('main section').forEach(s=>s.hidden=s.id!==page);
  document.querySelectorAll('nav button').forEach(b=>{
    b.classList.toggle('active',b.dataset.page===page);
    b.setAttribute('aria-pressed',String(b.dataset.page===page));
  });
  reset();
  window.scrollTo(0,0);
}
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>go(b.dataset.page));
function reset(){
  const box=byId('outcome');
  box.hidden=true;
  box.className='';
  box.replaceChildren();
  byId('label').textContent='Disclosure withheld';
  byId('hint').textContent='The outcome and accounting screen are hidden.';
  byId('reveal').textContent='Reveal disclosure →';
  byId('reveal').setAttribute('aria-expanded','false');
}
function display(){
  reset();
  const r=now[pick.value];
  byId('prev').disabled=pick.selectedIndex===0;
  byId('next').disabled=pick.selectedIndex===pick.length-1;
  byId('position').textContent=(pick.selectedIndex+1)+' / '+pick.length;
  byId('event').textContent=r.term+'-year '+(r.term>10?'bond':'note')+' · '+date(r.auction);
  byId('sub').textContent=(r.reopening?'Reopening':'New issue')+'   /   '+r.errors+' prior eligible errors';
  const alert=r.q1>cutoffs.q1;
  byId('flag').textContent=alert?'Q1 alert · Defer':'No Q1 alert · Retain';
  byId('flag').className='badge'+(alert?' alert':'');
  const indirect=r.x/100/r.cp;
  const pieces=[indirect,r.n-indirect,1-r.n];
  byId('bar').innerHTML=pieces.map((x,i)=>'<div style="flex:'+x+';background:'+colors[i]+'"></div>').join('');
  byId('key').innerHTML=pieces.map((x,i)=>'<div><i style="background:'+colors[i]+'"></i>'+['Indirect','Direct','Dealers'][i]+'<b>'+percent(x,1)+'</b></div>').join('');
  for(const [id,x] of Object.entries({x:r.x,n:r.n*100,ols:r.p,med:r.median}))byId(id).textContent=x.toFixed(2)+'%';
  byId('risks').innerHTML=['q0','q1','shrink','pool'].map((m,j)=>
    '<div class="riskline"><span>'+labels[m]+'</span><b>'+percent(r[m])+'</b></div><div class="track"><div style="width:'+percent(r[m])+';background:'+['#748eaa','#2154aa','#00776c','#748eaa'][j]+'"></div>'+
    (m==='q1'?'<em style="left:'+percent(cutoffs.q1)+'"></em>':'')+'</div>').join('');
  byId('threshold').textContent='Q1 alert above '+percent(cutoffs.q1)+' · Ties retained · Scale 0–100%';
  byId('clock').innerHTML=[['Last proxy label',r.max_label],['Last error label',r.last_error],['Auction result',r.auction],['Issue date',r.issue],['Simulated release',new Date(Date.parse(r.issue)+60*86400000).toISOString().slice(0,10)]].map(([k,x])=>'<li>'+k+'<b>'+date(x)+'</b></li>').join('');
}
function filter(){
  pick.replaceChildren();
  for(const r of records){
    if((!year.value||r.auction.startsWith(year.value))&&(!term.value||Number(term.value)===r.term))
      option(pick,date(r.auction)+'  ·  '+r.term+'Y'+(r.reopening?'  ·  Reopening':''),r.i);
  }
  display();
}
for(const y of [2022,2023,2024,2025])option(year,y,y);
for(const t of [2,3,5,7,10,30])option(term,t+' years',t);
year.onchange=term.onchange=filter;
pick.onchange=display;
for(const k of ['prev','next'])byId(k).onclick=()=>{pick.selectedIndex+=k==='prev'?-1:1;display()};
byId('reveal').onclick=()=>{
  const box=byId('outcome');
  if(!box.hidden){reset();return}
  const r=now[pick.value],b=later[pick.value],error=r.p-b.y,big=Math.abs(error)>5;
  const msg=b.approved?'Approved for scoring':'Provisional · Excluded from scoring';
  byId('label').textContent=msg;
  byId('hint').textContent='Simulated release '+date(b.release)+' · Workbook gross minus result gross '+b.gap.toLocaleString('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0});
  byId('reveal').textContent='Hide disclosure';
  byId('reveal').setAttribute('aria-expanded','true');
  box.hidden=false;
  box.className=b.approved?'':'excluded';
  box.innerHTML='<h3>'+(b.approved?(big?'Large proxy error':'Within the five-point band'):'Gross discrepancy exceeds $500,000')+'</h3>'+
    stats([['Adjusted share',b.y.toFixed(2)+'%'],['Signed OLS error',(error>0?'+':'')+pp(error)],['Absolute median error',pp(Math.abs(r.median-b.y))]])+
    '<p>'+(b.approved?(r.q1>cutoffs.q1?(big?'Q1 flagged this large miss.':'Q1 raised a false alert.'):(big?'Q1 did not flag this large miss.':'Q1 retained this estimate.')):'All outcome values above are provisional. This record is excluded from alert precision. The discrepancy does not identify a foreign allocation error.')+'</p>';
  box.scrollIntoView({block:'nearest'});
};
byId('case').onclick=byId('example').onclick=()=>{
  go('explorer');year.value=term.value='';filter();
  const key=byId('example').dataset;
  const index=records.findIndex(r=>r.auction===key.auction && r.term===Number(key.term) && r.issue===key.issue);
  if(index<0)throw Error('Missing saved case');
  pick.value=index;display();pick.focus({preventScroll:true});
};
const h=audit.primary;
byId('counts').innerHTML=stats([['Issued',audit.issued],['Approved',h.n],['Excluded',audit.excluded],['Large errors',h.events]]);
byId('scores').innerHTML=tabulate(['Warning','Brier ↓','Mean risk'],risks.map(r=>[labels[r.model],Number(r.brier).toFixed(6),percent(r.mean_q,1)]));
byId('interval').innerHTML='<strong>'+h.gain.toFixed(6)+'</strong><p>Q0 minus Q1 Brier loss. Negative favors Q0.</p>'+tabulate(['Blocks','95% lower','Upper'],[3,6].map(n=>[n+' months',h['low'+n].toFixed(6),h['high'+n].toFixed(6)]))+'<p>Six months is a sensitivity. The shrunk rate had the lowest observed Brier loss.</p>';
const bins=calibration.filter(x=>x.model==='q1'&&+x.n);
byId('cal').innerHTML=tabulate(['Count','Mean risk','Observed'],bins.map(x=>[x.n,percent(x.pred,1),percent(x.observed,1)]))+
  '<svg viewBox="0 0 380 94" role="img" aria-label="Mean risk in blue, observed rate in green, scale zero to one hundred percent">'+bins.map((x,i)=>'<rect x="0" y="'+(i*23+5)+'" width="'+(376*x.pred)+'" height="6" fill="#2154aa"/><rect x="0" y="'+(i*23+12)+'" width="'+(376*x.observed)+'" height="6" fill="#00776c"/>').join('')+'</svg><p class="note">Blue shows mean risk. Green shows observed frequency. Scale 0–100%.</p>';
function coverage(){
  const a=deferral.filter(x=>x.rule==='ex post'&&+x.target===+target.value);
  byId('retained').innerHTML=tabulate(['Rank by','MAE','Miss rate'],a.map(x=>[labels[x.model],pp(+x.mae),percent(x.failure_rate,1)]));
}
for(let n=50;n<=100;n+=10)option(target,n+'%',n/100);
target.value='0.8';target.onchange=coverage;coverage();
const {alert:a,other:b}=audit.post_test;
byId('selection').textContent=a.excluded+' of '+a.issued+' alerts were excluded ('+a.excluded_pct+'%), compared with '+b.excluded+' of '+b.issued+' other decisions ('+b.excluded_pct+'%). Only '+a.approved+' alerts could be scored. The '+a.hits+' large misses among approved alerts imply '+percent(a.hits/a.approved,1)+' precision among evaluated alerts only.';
filter();go('explorer');
