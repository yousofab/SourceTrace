const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const data=html.match(/application\/json">(.+?)<\/script>/)[1];
const script=html.split('<script>')[1].split('</script>')[0];
class Element{
 constructor(tag){this.tag=tag;this.children=[];this.value=''}
 append(child){this.children.push(child)}
 replaceChildren(){this.children=[];this.textContent=''}
 setAttribute(){}
 checkValidity(){return true}
 click(){this.onclick?.()}
}
const samples=[],nodes={},document={documentElement:{},hidden:false,addEventListener(){},createElement:t=>new Element(t),
 getElementById:id=>nodes[id]??=new Element(id),querySelector:()=>({textContent:data})};
let now=1700000000000;
class Clock extends Date{static now(){return now}}
let saved;
const context=vm.createContext({document,performance,Date:Clock,Blob,URL:{createObjectURL(blob){saved=blob;return 'blob:test'}},setTimeout(){}});
const run=src=>vm.runInContext(src,context);
run(script);
const children=()=>nodes.box.children,buttons=()=>children().filter(t=>t.tag==='button');
let mode;function launch(reader,lang,demo){
 run('fa='+lang+';home()');
 let inputs=children().flatMap(c=>[c,...c.children]).filter(t=>t.tag==='input');
 inputs[0].value='QA9';inputs[1].value='36';inputs[2].checked=demo;inputs[3].checked=true;
 children().flatMap(c=>c.children).find(t=>t.tag==='select').value=mode;buttons()[reader?2:1].click();
}
function until(phase){
 for(let i=0;i<600;i++){
 if(run('s.phase')===phase)return;
 const area=children().find(x=>x.tag==='textarea');if(area)area.value='<test>';
 const b=buttons();b[area?0:i%Math.min(3,b.length)].click()
 }
 throw Error('unreachable '+phase)
}
async function test(){
 for(mode of ['adaptive','guarded','prior','full','fixed'])for(let lang of [true,false]){
 launch(false,lang,false);until('wait');
 assert.equal(run('s.log.length'),52);
 buttons()[1].click();assert.equal(run('s.phase'),'wait');
 buttons()[0].click();run('home()');
 let file=children().find(e=>e.type==='file');file.files=[saved];await file.onchange();
 assert.equal(run('s.phase'),'wait');now+=604800001;buttons()[1].click();until('end');
 buttons()[0].click();let x=JSON.parse(await saved.text());
 assert.equal(x.log.length,72);samples.push(x);
 const reports=x.log.slice(32);assert.equal(new Set(reports.map(z=>z.id)).size,40);
 assert(reports.every(z=>z.pick.ask?z.events.length===4&&'ideaReport' in z&&'draftReport' in z:z.events.length===1&&!('ideaReport' in z)));
 assert.equal(reports.filter(z=>z.pick.ask).length,mode==='full'?40:20);
 assert.equal(reports.filter(z=>z.pick.ask&&z.old).length,mode==='full'?32:16);
 assert.equal(x.mode,mode);assert.equal(x.posteriorSummary.length,4);
 assert(Number.isFinite(x.sensitivity.augmented));if(mode==='full')assert.equal(x.sensitivity.simple,x.sensitivity.augmented);
 for(const row of reports)if(row.pick.partnerCenter!==undefined){const twin=reports.find(t=>t.id===row.pick.partner);assert.equal(twin.pick.center,row.pick.partnerCenter);assert.equal(twin.pick.pi+row.pick.pi,1);assert.notEqual(twin.pick.ask,row.pick.ask)}
 assert(Math.abs(x.posterior.reduce((a,b)=>a+b,0)-1)<1e-9);
 assert.equal(reports.filter(z=>z.old).length,32);
 launch(true,lang,false);until('readerEnd');assert.equal(run('s.log.length'),32);samples.push(run('s'));
 launch(false,lang,true);until('wait');buttons()[1].click();until('end');
 assert.equal(run("s.log.filter(z=>z.phase!=='write').length"),8);
 }
 console.log('All five modes, both languages, full sessions, checkpoint, short demo and reader passed')
}
test().catch(e=>{console.error(e);process.exit(1)});
const api=require('./policy.js');
assert(Math.abs(api.prior.reduce((a,b)=>a+b)-1)<1e-12);
const a={A:0,B:1,F:1,T:1,old:1},b={...a,A:1};
const entropy=p=>{
 let h=0;
 for(let i=0;i<81;i+=9){
  let q=p.slice(i,i+9).reduce((a,b)=>a+b);
  h-=q*Math.log2(q)
 }
 return h
};
let p=api.prior;
for(let trial=0;trial<20;trial++){
 const z=api.prob(a).reduce((v,x,i)=>v+x*p[i],0);
 const direct=entropy(p)-z*entropy(api.update(p,a,1))-(1-z)*entropy(api.update(p,a,0));
 assert(Math.abs(direct-api.gain(p,a))<1e-12);
 assert.strictEqual(api.update(p,a,2),p);
 assert.strictEqual(api.update(p,a,null),p);
 const d=api.choose(p,a,b,'guarded',.33);
 assert(d.pi>=.4&&d.pi<=.6);
 p=api.update(p,a,trial%2)
}
console.log('Marginal entropy identity and bounds passed');
