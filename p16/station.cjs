const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {randomBytes,randomInt,createHash}=require('node:crypto');
const read=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const core=read('../p14/core.js').split('function validate')[0];
const plan=new Function(core+';return plan')();
const html=read('../p14/index.html').split('const $=id=>')[0].replace("connect-src 'none'","connect-src 'self'")+core+read('task.js')+'</script></html>';
const H=3600000;
function check(b){if(!b)throw Error('Rejected')}
function next(d,now){
 if(!d.visits[0])return 0;
 const t=(now-d.visits[0].at)/H;
 if(!d.visits[1]&&t>=20&&t<=28)return 1;
 if(!d.visits[7]&&t>=144&&t<=192)return 7;
 return null
}
function ids(d,w){
 return plan(d.v).filter((x,k)=>w!==1||(d.mask>>(k%12)&1)===Math.floor(k/12)).map(x=>x.id)
}
function validate(d,w,rows){
 const keys=new Set(ids(d,w));
 check(Array.isArray(rows)&&rows.length===keys.size);
 for(const r of rows){
  check(Array.isArray(r)&&r.length===(w===0?4:w===7?4:3)&&keys.delete(r[0]));
  const [,a,c,b]=r;
  check([0,1,2,3].includes(a)&&[0,1,2,3,4].includes(c)&&(a<2||c===0));
  if(w!==1)check(Number.isInteger(b)&&b>=0&&b<=(w?4:3))
 }
}
function station(dir,origin,clock=Date.now){
 const root=path.resolve(__dirname,'..');
 check(path.isAbsolute(dir));fs.mkdirSync(dir,{recursive:true,mode:0o700});
 dir=fs.realpathSync(dir);check(!dir.startsWith(root+path.sep)&&dir!==root);
 const file=code=>{check(typeof code==='string'&&/^[a-f0-9]{32}$/.test(code));return path.join(dir,createHash('sha256').update(code).digest('hex')+'.st16.json')};
 function invite(){
  const code=randomBytes(16).toString('hex');
  fs.writeFileSync(file(code),JSON.stringify({v:randomInt(64),mask:randomInt(4096),frame:randomInt(2),visits:{}}),{flag:'wx',mode:0o600});return code
 }
 function act(o){
  const f=file(o.code),d=JSON.parse(fs.readFileSync(f,'utf8')),now=clock(),w=next(d,now);
  if(o.action==='withdraw'&&o.confirm===true){fs.unlinkSync(f);return {deleted:true}}
  const t=d.visits[0]?.at;
  if(o.action==='open'){
   if(w===null)return {wave:null,done:!!d.visits[7],base:t};
   return {wave:w,lang:d.lang,items:w?ids(d,w):plan(d.v),frame:w?undefined:d.frame}
  }
  check(o.action==='save'&&o.wave===w&&w!==null&&o.agree===true&&['en','fa'].includes(o.lang)&&(!d.lang||d.lang===o.lang));
  validate(d,w,o.rows);d.lang=o.lang;
  d.visits[w]={rows:o.rows,at:now,consent:'16.0'};
  const tmp=f+'.'+randomBytes(8).toString('hex')+'.tmp';
  fs.writeFileSync(tmp,JSON.stringify(d),{mode:0o600,flag:'wx',flush:true});
  fs.renameSync(tmp,f);return {saved:true,base:d.visits[0].at}
 }
 const server=http.createServer(async(req,res)=>{
  res.setHeader('Cache-Control','no-store');res.setHeader('X-Frame-Options','DENY');res.setHeader('Referrer-Policy','no-referrer');
  function end(status,data,type='application/json'){res.writeHead(status,{'Content-Type':type});res.end(data)}
  try{
   if(req.method==='GET'&&req.url==='/')return end(200,html,'text/html; charset=utf-8');
   check(req.method==='POST'&&req.url==='/visit'&&req.headers.origin===origin&&req.headers['content-type']==='application/json');
   let body='';for await(const chunk of req){body+=chunk;check(body.length<=6000)}
   end(200,JSON.stringify(act(JSON.parse(body))))
  }catch{end(400,'{}')}
 });
 return {invite,server,act}
}
module.exports={station,html,plan,ids,next};
if(require.main===module){
 const origin=process.env.ST16_ORIGIN||'http://127.0.0.1:8616';
 check(origin==='http://127.0.0.1:8616'||(new URL(origin).protocol==='https:'&&new URL(origin).origin===origin));
 const app=station(process.argv[2],origin);
 if(process.argv[3]==='invite')console.log(app.invite());
 else app.server.listen(8616,'127.0.0.1',()=>console.log(origin))
}
