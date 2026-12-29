const {start,render,plan}=require('./station.cjs'),fs=require('fs'),os=require('os'),path=require('path'),assert=require('assert/strict');
const {randomUUID}=require('node:crypto');
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'st15-'));
const server=start(dir);
server.on('listening',async()=>{
 try{
  const url=server.url,origin=new URL(url).origin;
  const html=await (await fetch(url)).text();
  new Function(html.split('<script>')[1].split('</script>')[0]);
  assert(html.includes('15   /   STATION')&&!html.includes('download(validate(d)'));
  const d={id:randomUUID(),list:0,version:'14.0',consent:'pilot14-v1',duration:85000,lang:'fa',study:plan(0).map(x=>[x.id,1000]),rows:plan(0).map(x=>[x.id,1,1,0,500,500,0])};
  const post=async(session,deposit=true,o=origin)=>(await fetch(url+'/save',{method:'POST',headers:{Origin:o,'Content-Type':'application/json'},body:JSON.stringify({deposit,session})})).status;
  assert.equal(await post(d,false),400);assert.equal(await post(d,true,'null'),403);
  for(const x of [{consent:'demo'},{consent:'pilot14-cloud'},{name:'x'},{rows:[]}]){
    assert.equal(await post({...d,...x}),400)
  }
  assert.equal(fs.readdirSync(dir).length,0);
  assert.equal(await post(d),201);assert.equal(await post(d),201);
  assert.equal(await post({...d,lang:'en'}),409);
  assert.equal(fs.readdirSync(dir).length,1);
  assert.equal((await fetch(url+'/save')).status,403);
  assert.deepEqual(JSON.parse(fs.readFileSync(path.join(dir,d.id+'.st14.json'))),d);
  console.log('PASS station consent, origin, schema, idempotency, conflict, private storage')
 }finally{server.close();fs.rmSync(dir,{recursive:true})}
})
