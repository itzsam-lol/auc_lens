const {chromium}=require('playwright');
const assert=require('node:assert/strict'), path=require('node:path'),fs=require('node:fs'),{pathToFileURL}=require('node:url');
(async()=>{
 const b=await chromium.launch({channel:process.env.BROWSER_CHANNEL||'chrome',headless:true});
 try {
 const page=await b.newPage({offline:true,viewport:{width:1440,height:1060}});
 const errors=[];
 page.on('pageerror',e=>errors.push(String(e)));
 page.on('request',r=>{if(!r.url().startsWith('file:'))errors.push('network')});
 await page.goto(pathToFileURL(path.resolve(__dirname,'../demo/index.html')).href);
 const raw=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../results/frozen.json')));
 const snap=async name=>{if(process.argv[2])await page.screenshot({path:path.join(process.argv[2],name+'.png'),fullPage:true})};
 await snap('explorer');
 const metrics=await page.evaluate(({rows,cutoffs})=>{
  const el=id=>document.getElementById(id),sel=(id,i)=>{let x=el(id);x.selectedIndex=i;x.dispatchEvent(new Event('change'))};
  function check(v,k){if(!v)throw Error(k)}
  const hidden=()=>check(el('outcome').hidden&&!el('outcome').textContent&&!el('outcome').className&&!el('hint').textContent.includes('gross')&&el('reveal').getAttribute('aria-expanded')==='false','disclosure');
  let tested=0,filters=0,excluded=0,alerts=0;
  for(let y=0;y<5;y++){
   sel('year',y);
   for(let t=0;t<7;t++){
    sel('term',t);hidden();
    const ids=rows.map((r,i)=>i).filter(i=>(!y||rows[i].auction.startsWith(el('year').value))&&(!t||rows[i].term===+el('term').value));
    check(ids.length&&ids.join()===Array.from(el('pick').options,x=>x.value).join(),'filters');filters++;
    el('reveal').click();
   }
  }
  sel('year',0);sel('term',0);
  for(let i=0;i<rows.length;i++){
   sel('pick',i);hidden();
   const r=rows[i],yes=r.q1>cutoffs.q1;
   check(el('ols').textContent===r.p.toFixed(2)+'%'&&el('med').textContent===r.median.toFixed(2)+'%','estimate');
   check(el('flag').classList.contains('alert')===yes,'alert');
   for(const key of ['q0','q1','shrink','pool'])check(el('risks').innerText.includes((100*r[key]).toFixed(2)+'%'),'risk');
   el('reveal').click();check(!el('outcome').hidden&&el('outcome').innerText.includes(r.y.toFixed(2)+'%'),'label');
   check(el('outcome').classList.contains('excluded')===!r.approved,'screen');
   check(el('label').textContent.includes(r.approved?'Approved':'Provisional'),'eligibility');
   if(!r.approved)excluded++;if(yes)alerts++;tested++;
  }
  el('prev').click();hidden();el('reveal').click();el('next').click();hidden();
  el('example').click();hidden();check(rows[+el('pick').value].auction==='2022-11-21'&&rows[+el('pick').value].term===2,'case');
  el('reveal').click();check(el('outcome').textContent.includes('7.48'),'case accuracy');el('reveal').click();hidden();
  for(let i=0;i<6;i++){sel('target',i);check(el('retained').querySelectorAll('tbody tr').length===4,'coverage')}
  sel('target',3);return {tested,filters,excluded,alerts}
 },raw);
 assert.deepEqual(metrics,{tested:288,filters:35,excluded:95,alerts:66});
 for(const width of [1440,1024,881,768,390,320]){
  await page.setViewportSize({width,height:900});
  const check=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('article,section,table')].every(t=>t.scrollWidth<=t.clientWidth+1)),String(width));
  for(const key of ['evidence','methods','explorer']){
    await page.click('[data-page='+key+']');await check();
    if(key==='evidence'&&width===1440)await snap('findings');
  }
  await page.click('#example');await page.click('#reveal');await check();
  if(width===390)await snap('mobile');
  if(width===1440)await snap('case');
  await page.click('#reveal');await page.selectOption('#pick',{index:0});
 }
 assert.deepEqual(errors,[]);
 console.log(JSON.stringify({metrics,errors,chrome:b.version(),playwright:require('playwright/package.json').version,widths:[1440,1024,881,768,390,320]}));
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
