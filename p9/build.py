from pathlib import Path
root=Path(__file__).parent
page=(root.parent/'p7/index.html').read_text(encoding='utf8')
page=page.replace("version='7.0'","version='9.0'").replace('SourceTrace / 07','SourceTrace / 09').replace('SourceTrace · 07','SourceTrace · 09').replace('ST7-','ST9-')
code=(root/'policy.js').read_text(encoding='utf8')
page=page.replace('const bank=',code+"""
function screening(q){
 const first=q.find(x=>x.old),foil=q.find(x=>!x.old);
 return q.filter(x=>ST9.key(x)===ST9.key(first)||ST9.key(x)===ST9.key(foil))
}
function probe(row,x,q){
 const key=ST9.key(x),past=s.log.find(t=>t.phase===s.phase&&ST9.key(t)===key);
 const enrich=t=>{
   const w=s.log.find(r=>r.phase==='write'&&r.id===t.id);
   return {...t,A:w?.ideaUsed,B:w?.draftUsed}
 };
 if(s.mode==='full')row.pick={pi:1,ask:true};
 else if(past)row.pick={pi:1-past.pick.pi,ask:!past.pick.ask,partner:past.id,center:past.pick.partnerCenter};
 else{
   const other=q.find(t=>t.id!==x.id&&ST9.key(t)===key);
   const u=s.draws[x.id],d=ST9.choose(s.posterior,enrich(x),enrich(other),s.mode,u);
   const center=t=>{const z=enrich(t);return !t.old||z.A===undefined||z.B===undefined?0:ST9.prob(z).reduce((a,v,i)=>a+s.posterior[i]*(v-.5),0)};
   row.pick={center:center(x),partnerCenter:center(other),pi:d.pi,ask:d.first,partner:other.id,u,gainFirst:d.gainFirst,gainSecond:d.gainSecond}
 }
}
function estimate(){
 const records=s.log.filter(t=>t.phase==='late'&&t.old);
 if(s.demo||records.length!==16)return null;
 let simple=0,augmented=0,omitted=0;
 for(const t of records){
   const z=t.pick,sign=(2*t.I-1)*(2*t.F-1)/4;
   const answered=t.ideaReport===0||t.ideaReport===1;
   if(z.ask&&!answered)omitted++;
   const y=answered?t.ideaReport-.5:0,w=z.ask?1/z.pi:0;
   simple+=sign*w*y;
   augmented+=sign*((z.center||0)+w*(y-(z.center||0)))
 }
 return {simple,augmented,omitted,scoring:'unsure and declined coded midpoint for sensitivity only'}
}
function learn(row){
 if(row.old&&row.pick?.ask){
   const w=s.log.find(t=>t.phase==='write'&&t.id===row.id);
   if(w&&w.refused===undefined)s.posterior=ST9.update(s.posterior,{...row,A:w.ideaUsed,B:w.draftUsed},row.ideaReport)
 }
}
const bank=""")
page=page.replace(" function start(phase){",""" const labelMode=el('label',L('شیوهٔ پرسش از نویسنده ','Writer probes ')),mode=el('select','',labelMode);
 for(const [id,f,e] of [['fixed','ثابت تصادفی','Fixed random'],['guarded','بیزی با احتمال محدود','Guarded Bayesian'],['adaptive','بیزی تطبیقی','Adaptive Bayesian'],['prior','فقط پیشین','Prior only'],['full','پرسش کامل','Full']]){
   const option=el('option',L(f,e),mode);option.value=id
 }
 mode.value='fixed';
 el('small',L('حالت کوتاه فقط برای تمرین است. انتخاب «پرسش کامل» همهٔ پرسش‌ها را نشان می‌دهد.','Short mode is practice only. Full mode asks every source probe.'));
 function start(phase){""")
page=page.replace('s={version,code:',"s={version,mode:mode.value,posterior:ST9.prior.slice(),draws:Array.from({length:64},()=>Math.random()),code:")
page=page.replace('if(x.version!==version||',"""if(!['full','fixed','prior','adaptive','guarded'].includes(x.mode)||!Array.isArray(x.posterior)||x.posterior.length!==81||!x.posterior.every(v=>Number.isFinite(v)&&v>=0)||Math.abs(x.posterior.reduce((a,b)=>a+b,0)-1)>1e-8||!Array.isArray(x.draws)||x.draws.length!==64||!x.draws.every(v=>Number.isFinite(v)&&v>=0&&v<1)||x.version!==version||""")
page=page.replace('queue(z).slice(0,4)','screening(queue(z))').replace(':q.slice(0,4);',":p==='reader'?q.slice(0,4):screening(q);")
page=page.replace('function next(){s.log.push(row);','function next(){learn(row);s.log.push(row);')
page=page.replace(",skip],()=>source(0))",",skip],()=>{probe(row,x,q);if(row.pick.ask)source(0);else next()})")
page=page.replace("reset(L('پایان تمرین','Session complete'));","""reset(L('پایان تمرین','Session complete'));
 if(p==='end'){
   const trials=s.log.filter(t=>t.pick);
   el('article',L('تعداد موارد دارای پرسش منشأ','Items with source probes')+' · '+trials.filter(t=>t.pick.ask).length+' / '+trials.length);
   s.posteriorSummary=ST9.summary(s.posterior);s.sensitivity=estimate()
 }""")
(root/'index.html').write_text(page,encoding='utf8')
