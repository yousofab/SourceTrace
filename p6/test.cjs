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
function launch(reader,lang,demo){
 run('fa='+lang+';home()');
 let inputs=children().flatMap(c=>[c,...c.children]).filter(t=>t.tag==='input');
 inputs[0].value='QA9';inputs[1].value='36';inputs[2].checked=demo;inputs[3].checked=true;
 buttons()[reader?2:1].click();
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
 for(let lang of [true,false]){
 launch(false,lang,false);until('wait');
 assert.equal(run('s.log.length'),80);
 buttons()[1].click();assert.equal(run('s.phase'),'wait');
 buttons()[0].click();run('home()');
 let file=children().find(e=>e.type==='file');file.files=[saved];await file.onchange();
 assert.equal(run('s.phase'),'wait');now+=604800001;buttons()[1].click();until('end');
 buttons()[0].click();let x=JSON.parse(await saved.text());
 assert.equal(x.log.length,112);samples.push(x);
 const reports=x.log.slice(48);assert.equal(new Set(reports.map(z=>z.id)).size,64);
 assert(reports.every(z=>z.events.length===4 && 'ideaReport' in z && 'draftReport' in z));
 assert.equal(reports.filter(z=>z.old).length,48);
 launch(true,lang,false);until('readerEnd');assert.equal(run('s.log.length'),48);samples.push(run('s'));
 launch(false,lang,true);until('wait');buttons()[1].click();until('end');
 assert.equal(run("s.log.filter(z=>z.phase!=='write').length"),8);
 }
 const plans=run('Array.from({length:128},(_,v)=>plan(v))');
 const cards=run("[true,false].map(flag=>{fa=flag;return bank.flatMap((_,id)=>[0,1].flatMap(F=>[0,1].map(J=>display({id,F,J}))))})");
 console.log(JSON.stringify({plans,cards,samples}))
}
test().catch(e=>{console.error(e);process.exit(1)});
