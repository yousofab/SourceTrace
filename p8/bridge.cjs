// Run the checked-in v7 page in the project's minimal DOM, with a synthetic clock.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/../p7/index.html','utf8');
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
const context=vm.createContext({document,performance:{now:()=>now},Date:Clock,Blob,URL:{createObjectURL(blob){saved=blob;return 'blob:test'}},setTimeout(){}});
const run=src=>vm.runInContext(src,context);
run(script);
const children=()=>nodes.box.children,buttons=()=>children().filter(t=>t.tag==='button');
function launch(reader,lang,demo){
 run('fa='+lang+';home()');
 let inputs=children().flatMap(c=>[c,...c.children]).filter(t=>t.tag==='input');
 inputs[0].value='QA9';inputs[1].value='36';inputs[2].checked=demo;inputs[3].checked=true;
 buttons()[reader?2:1].click();
}
if(process.argv[2]==='schedule'){
 console.log(JSON.stringify(run("Array.from({length:256},(_,v)=>{s={v};return ['write','early','late'].map(queue)})")))
}else{
 const batch=JSON.parse(fs.readFileSync(0,'utf8'));
 const exports8=[];
 for(const a of batch){
  run('fa='+Boolean(a.fa)+';home()');
  let inputs=children().flatMap(c=>[c,...c.children]).filter(t=>t.tag==='input');
  inputs[0].value='SIM'+a.v; inputs[1].value=String(a.v); inputs[2].checked=false; inputs[3].checked=true;
  buttons()[1].click();
  for(let i=0;i<32;i++){
   for(let field of ['idea','draft']){
    let area=children().find(x=>x.tag==='textarea');area.value='SYNTHETIC';
    const b=buttons();now+=1500;
    b[b.length===3&&!a.use[i][field]?1:0].click();
   }
  }
  for(let i=0;i<40;i++){
   if(i===20){assert.equal(run('s.phase'),'wait');now+=604800001;buttons()[1].click()}
   for(let [which,ms] of a.clicks[i]){now+=ms;buttons()[which].click()}
  }
  assert.equal(run('s.phase'),'end');
  const obj=run('s');obj.synthetic=true;exports8.push(obj)
 }
 console.log(JSON.stringify(exports8))
}
