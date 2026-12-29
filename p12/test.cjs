const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const data="";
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
const files=new Map();
const window={showDirectoryPicker:async()=>({name:'mock',getFileHandle:async name=>({createWritable:async()=>({write:async data=>files.set(name,data),close:async()=>{}})})})};
const context=vm.createContext({window,crypto:require("crypto").webcrypto,document,performance,Date:Clock,Blob,URL:{createObjectURL(blob){saved=blob;return 'blob:test'}},setTimeout(){}});
const run=src=>vm.runInContext(src,context);
run(script);
const children=()=>nodes.box.children,buttons=()=>children().filter(t=>t.tag==='button');
const inputs=()=>children().flatMap(c=>c.children).filter(x=>x.tag==='input');
async function test(){
 const assignments=fs.readFileSync(__dirname+'/allocation.csv','utf8').trim().split('\n').slice(1).map(l=>l.split(',').map(Number));
 for(let v=0;v<64;v++){
   const a=run('plan('+v+')');
   assert.equal(new Set(a.map(x=>x.id)).size,48);
   a.forEach((x,i)=>assert.deepEqual([v,x.t,x.id,x.I,x.E,x.J],assignments[v*48+i]));
 }
 for(let lang of [true,false])for(let design of ['practical']){
   run('fa='+lang+';home()');inputs()[1].checked=false;await run('choose()');
   children().flatMap(c=>c.children).find(x=>x.tag==='select').value=design;
   buttons()[2].click();
   for(let j=0;j<48;j++)buttons()[0].click();
   for(let t=0;t<4;t++){
     assert.equal(run('s.stage'),'wait');
     if(t===1){
       buttons()[0].click();run('home()');
       const file=inputs()[2];file.files=[saved];await file.onchange();await run('choose()');
       assert.equal(run('s.stage'),'wait');
       if(design!=='endpoints'){buttons()[1].click();assert.equal(run('s.stage'),'wait')}
     }
     now=run('s.origin+times[s.design][s.t]*3600000');
     buttons()[1].click();
     for(let k=0;k<12;k++){
       assert.equal(children().some(x=>x.tag==='aside'),run('plan(s.v).find(x=>x.id===s.test[s.t][s.i]).J!==-1'));
       buttons()[k%4].click();if(k%4<2)buttons()[k%4].click()
     }
   }
   assert.equal(run('s.stage'),'done');buttons()[0].click();
   const x=JSON.parse(await saved.text());assert.equal(x.rows.length,48);
   for(let j=0;j<48;j++){
     assert.equal(x.rows[j][1],[1,0,2,null][j%4]);
     assert.equal(x.rows[j][3],[1,2,null,null][j%4]);
     assert.equal(x.rows[j][5],[0,24,72,168][Math.floor(j/12)]*3600)
   }
   await run('pending');
   assert.deepEqual(JSON.parse(files.get(x.code+'.result.json')),x);
   if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(x))
 }
 console.log('Lists, both languages, timing, checkpoint, folder and export passed.')
}
test().catch(e=>{console.error(e);process.exit(1)});
