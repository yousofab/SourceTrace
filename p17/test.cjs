const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
class Element{
 constructor(tag){this.style={};this.tag=tag;this.children=[];this.value=''}
 append(child){this.lastChild=child;child.parentNode=this;this.children.push(child)}
 replaceChildren(){this.children=[];this.textContent=''}
 remove(){this.parentNode.children=this.parentNode.children.filter(x=>x!==this)}
 setAttribute(){}
 click(){return this.onclick?.()}
}
const nodes={},html=fs.readFileSync(__dirname+'/index.html','utf8');
let clock=0;
const document={hidden:false,addEventListener(){},documentElement:{},getElementById:id=>nodes[id]??=new Element(id),createElement:t=>new Element(t)};
const ctx=vm.createContext({document,window:{scrollTo(){}},crypto:require('node:crypto').webcrypto,performance:{now:()=>clock+=600},requestAnimationFrame:f=>f()});
const js=s=>vm.runInContext(s,ctx);
js(html.split('<script>')[1].split('</script>')[0]);
const click=(i=0)=>nodes.panel.children.filter(x=>x.tag==='button')[i].click();
for(let j=0;j<1000;j++){
 const a=js('schedule()');
 assert.equal(new Set(a.map(x=>x.id)).size,24);
 assert.equal(new Set(a.map(x=>[x.arm,x.truth,x.other].join())).size,24)
}
for(const lang of ['fa','en']){
 if(lang==='en')click();
 click(1);
 for(let stage=0;stage<2;stage++){for(let i=0;i<24;i++)click();click()}
 for(let i=0;i<24;i++){click();click(1+js('list[k].pos'))}
 assert.equal(js('rows.length'),24);assert.equal(js('events.length'),96);
 assert(js('rows.every(x=>x.answer===x.truth&&x.ms===600)'));
 if(process.argv[2])fs.writeFileSync(process.argv[2]+'/'+lang+'.st17.json',JSON.stringify({version:'17-review',lang,rows:js('rows'),events:js('events')}));
 click(1);assert.equal(js('rows.length'),0)
}
console.log('PASS 1000 schedules and both full language flows')
