const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
class Element{
 constructor(tag){this.style={};this.tag=tag;this.children=[];this.value=''}
 append(child){child.parentNode=this;this.children.push(child)}
 replaceChildren(){this.children=[];this.textContent=''}
 remove(){this.parentNode.children=this.parentNode.children.filter(x=>x!==this)}
 setAttribute(){}
 click(){return this.onclick?.()}
}
const {station,html,next,ids,plan}=require('./station.cjs'),os=require('node:os'),path=require('node:path');
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'st16-'));
let clock=0;
const origin='https://research.example',app=station(dir,origin,()=>clock);
const H=3600000;
async function flow(lang){
 clock=0;
 const code=app.invite(),nodes={};
 const document={documentElement:{},getElementById:id=>nodes[id]??=new Element(id),createElement:t=>new Element(t),querySelectorAll:()=>[]};
 const ctx=vm.createContext({document,window:{scrollTo(){}},confirm:()=>true,AbortSignal,fetch:async(url,opt)=>{
   const response=await fetch('http://127.0.0.1:'+app.server.address().port+url,{...opt,headers:{...opt.headers,Origin:origin}});return response
 }});
 const js=s=>vm.runInContext(s,ctx);
 js(html.split('<script>')[1].split('</script>')[0]);
 const walk=x=>[x,...x.children.flatMap(walk)],all=t=>walk(nodes.panel).filter(x=>x.tag===t);
 const click=(i=0)=>all('button')[i].click();
 if(lang==='en')click();
 for(let w of [0,1,7]){
  clock=w*24*H;
  all('input')[0].value=code;await click(1);
  assert.equal(js('visit.wave'),w);
  click();assert(all('input').length);
  all('input')[0].checked=true;click();
  if(!w)for(let k=0;k<24;k++)click();
  for(let k=0;k<(w===1?12:24);k++){
   click(k%4);if(k%4<2)click(2);if(!w)click(1)
  }
  if(w===7)for(let k=0;k<24;k++)click(k%5);
  assert.equal(app.act({action:'open',code}).wave,w);
  const rows=js('rows');
  const msg={code,rows,lang,action:'save',wave:w,agree:true};
  assert.throws(()=>app.act({...msg,agree:false}));
  assert.throws(()=>app.act({...msg,rows:rows.slice(1)}));
  await click();assert.equal(js('code'),'');assert.throws(()=>app.act(msg));click();
 }
 const stored=fs.readdirSync(dir).map(name=>JSON.parse(fs.readFileSync(path.join(dir,name)))).find(x=>x.lang===lang);
 assert.equal(stored.visits[7].rows.length,24);
 assert.equal(app.act({code,action:'open'}).done,true);
 app.act({code,action:'withdraw',confirm:true});assert.throws(()=>app.act({code,action:'open'}));
}
app.server.listen(0,'127.0.0.1',async()=>{
 try{
  for(const [h,w] of [[19,null],[20,1],[28,1],[29,null],[144,7],[192,7],[193,null]])assert.equal(next({visits:{0:{at:0}}},h*H),w);
  for(let mask=0;mask<4096;mask++){
   const keys=new Set(ids({v:mask%64,mask},1));
   assert.equal(keys.size,12);
   assert.equal(new Set(plan(mask%64).filter(x=>keys.has(x.id)).map(x=>[x.i,x.e,x.j].join())).size,12)
  }
  const bad=await fetch('http://127.0.0.1:'+app.server.address().port+'/visit',{method:'POST',headers:{Origin:'https://other.example','Content-Type':'application/json'},body:'{}'});
  assert.equal(bad.status,400);
  await flow('fa');await flow('en');assert.equal(fs.readdirSync(dir).length,0);
  console.log('PASS FA/EN, three waves, real HTTP, simulated clock, 4096 masks, withdrawal, duplicate, consent')
 }finally{app.server.close();fs.rmSync(dir,{recursive:true})}
})
