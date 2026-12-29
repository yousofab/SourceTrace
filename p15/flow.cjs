const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
class Element{
 constructor(tag){this.tag=tag;this.children=[];this.value=''}
 append(child){child.parentNode=this;this.children.push(child)}
 replaceChildren(){this.children=[];this.textContent=''}
 remove(){this.parentNode.children=this.parentNode.children.filter(x=>x!==this)}
 setAttribute(){}
 click(){return this.onclick?.()}
}
async function run(file){
 const html=require('./station.cjs').render('test'),nodes={};
 const document={documentElement:{},hidden:false,addEventListener(){},createElement:t=>new Element(t),getElementById:id=>nodes[id]??=new Element(id)};
 let saved,clock=0;
 const ctx=vm.createContext({AbortSignal,fetch:async(url,opt)=>{assert.equal(url,'/test/save');saved=JSON.parse(opt.body);return {ok:true}},document,window:{scrollTo(){}},performance:{now:()=>clock+=900},crypto:require('node:crypto').webcrypto,Blob,confirm:()=>true,URL:{createObjectURL(blob){saved=blob;return 'blob:test'}},setTimeout(){}});
 const js=s=>vm.runInContext(s,ctx);
 js(html.split('<script>')[1].split('</script>')[0]);
 const walk=x=>[x,...x.children.flatMap(walk)];const buttons=()=>walk(nodes.panel).filter(x=>x.tag==='button');
 const click=(i=0)=>buttons()[i].click();
 for(let k=0;k<24;k++)assert.equal(js('new Set(Array.from({length:64},(_,i)=>plan(i)['+k+'].id)).size'),64);
 for(let v=0;v<64;v++)assert.equal(js('new Set(plan('+v+').map(x=>x.id)).size'),24);
 for(const fa of [true,false]){
  js('fa='+fa+';home()');
  if(file==='index'){
   click(2);click();assert.equal(js('pilot'),false);
   js("for(let t of $('panel').children)if(t.tag==='label')t.children[0].checked=true");click()
  }else{assert.equal(buttons().length,2);click(1)}
  click(1);click();
  for(let i=0;i<24;i++)click();
  click();
  for(let i=0;i<24;i++){
   if(i===12)click();
   click(i%4);if(i%4<2)click(3);click((i+1)%4)
  }
  if(file==='index'){
   assert.equal(saved,undefined);await click();assert(saved.deposit);const x=saved.session;saved=undefined;assert.equal(x.consent,"pilot14-v1");assert.equal(js("d"),null);global.example=x;assert.equal(x.rows.length,24);assert.equal(x.rows[0][2],4);
   assert.equal(x.lang,fa?'fa':'en');assert(x.rows.every(r=>r[4]===900&&r[5]===900))
  }else{assert.equal(js('d'),null);assert.equal(saved,undefined)}
 }
}
run('index').then(()=>console.log('PASS FA/EN full station flow')).catch(e=>{console.error(e);process.exit(1)});