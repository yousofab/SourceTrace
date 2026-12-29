// Supervised single-device station. No read API and no third-party content.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {randomUUID}=require('node:crypto');
const p=path.join(__dirname,'../p14');
const read=f=>fs.readFileSync(path.join(p,f),'utf8');
const {validate,metrics,merge,plan}=new Function(read('core.js')+read('stats.js')+';return {validate,metrics,merge,plan}')();
function render(key){
 const html=read('index.html').replace("connect-src 'none'","connect-src 'self'")
 .replace('14   /   LOCAL','15   /   STATION')
 .replace('const opt=add(',`add('aside',L('در پایان می‌توانید نتیجه را مستقیم روی همین رایانه پژوهشگر ذخیره کنید. فایل بدون رمز است. برای حذف بعدی شناسه رسید را نگه دارید.','At the end you may deposit an unencrypted result on this research computer. Keep your receipt ID for withdrawal.'));
 const opt=add(`)
 .replace(/  add\('small',cloud.*/, "  add('small',L('ثبت محلی اختیاری است. ارسال ابری انجام نمی‌شود.','Local deposit is optional. No cloud transfer.'));")
 .replace('در پایان خودتان درباره ذخیره فایل و تحویل خصوصی به پژوهشگر تصمیم می‌گیرید.','در پایان درباره ثبت محلی تصمیم می‌گیرید.')
 .replace('You choose whether to save and privately share the unencrypted file at the end.', 'You choose whether to deposit locally at the end.')
 .replace("opt.type='checkbox';","opt.type='checkbox';opt.parentNode.remove();")
 .replace('cloud=!!opt.checked','cloud=false')
 .replace(/  button\(L\('ذخیره اختیاری نتیجه'.*/, `  const receipt=d.id;
  const send=button(L('با ثبت روی رایانه پژوهشگر موافقم','I agree to save on this research computer'),async()=>{
    if(send.disabled||!d)return;
    const body=JSON.stringify({deposit:true,session:validate(d)});
    send.disabled=true;leave.disabled=true;
    try{
      const response=await fetch('/${key}/save',{method:'POST',headers:{'Content-Type':'application/json'},body,signal:AbortSignal.timeout(10000)});
      if(!response.ok)throw Error();
      d=null;page(L('ثبت شد','Saved'));
      add('p',L('شناسه را برای انصراف نگه دارید.','Keep this ID for withdrawal.'));
      add('code',receipt);button(L('پایان','Finish'),home)
    }catch{
      add('p',L('ثبت تایید نشد. شناسه را نگه دارید و از پژوهشگر بخواهید بررسی کند.','Save unconfirmed. Keep the ID and ask the researcher to check.'));
      add('code',receipt);send.disabled=false;leave.disabled=false
    }
  },true)
  const leave=button(L('خروج بدون ثبت','Leave without saving'),home);return`);
 if(!html.includes('/'+key+'/save')||html.includes('download(validate(d)')||!html.includes('opt.parentNode.remove()'))throw Error('Instrument mismatch');
 return html
}
function start(dir){
 if(!path.isAbsolute(dir)||path.relative(path.resolve(__dirname,'..'),dir).split(path.sep)[0]!=='..')throw Error('Choose an absolute private directory outside the repository');
 fs.mkdirSync(dir,{recursive:true,mode:0o700});
 const key=randomUUID(),html=render(key);
 const server=http.createServer(async(req,res)=>{
  res.setHeader('Cache-Control','no-store');res.setHeader('X-Frame-Options','DENY');
  const end=(code,s='')=>{res.writeHead(code);res.end(s)};
  const host='127.0.0.1:'+server.address().port;
  if(req.headers.host!==host)return end(403);
  if(req.method==='GET'&&req.url==='/'+key){
   res.setHeader('Content-Type','text/html; charset=utf-8');return end(200,html)
  }
  if(req.method!=='POST'||req.url!=='/'+key+'/save'||req.headers.origin!=='http://'+host||req.headers['content-type']!=='application/json')return end(403);
  try{
   let raw='';for await(const chunk of req){raw+=chunk;if(raw.length>16000)return end(413)}
   const obj=JSON.parse(raw);
   if(obj.deposit!==true||obj.session?.consent!=='pilot14-v1')return end(400);
   const d=validate(obj.session),file=path.join(dir,d.id+'.st14.json'),data=JSON.stringify(d);
   const tmp=path.join(dir,randomUUID()+'.tmp');
   fs.writeFileSync(tmp,data,{flag:'wx',mode:0o600,flush:true});
   try{fs.linkSync(tmp,file)}catch(e){
    if(e.code!=='EEXIST'||fs.readFileSync(file,'utf8')!==data)return end(409)
   }finally{fs.unlinkSync(tmp)}
   return end(201)
  }catch{return end(400)}
 });
 return server.listen(0,'127.0.0.1',()=>{server.url='http://127.0.0.1:'+server.address().port+'/'+key;if(require.main===module)console.log(server.url)})
}
module.exports={start,validate,metrics,merge,plan,render};
if(require.main===module)start(process.argv[2])
