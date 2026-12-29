let db=new Map(),lang='all',clean=false;
const fmt=x=>x==null?'—':x.toLocaleString('fa-IR',{maximumFractionDigits:1});
const pct=x=>x==null?'—':fmt(100*x)+'٪';
const pp=x=>x==null?'—':fmt(100*x);
function table(headers,rows){
 const t=add('table');
 for(const [i,row] of [headers,...rows].entries()){
  const tr=add('tr','',t);
  row.forEach(x=>add(i?'td':'th',x,tr))
 }
}
function draw(note=''){
 page('داشبورد پایلوت حافظه','PRIVATE  /  13');
 add('small','فایل‌های نتیجه یا پشتیبان را انتخاب کنید. داده‌ها فقط در حافظه این صفحه می‌مانند. پیش از خروج از کل بانک نسخه پشتیبان بگیرید.');
 const input=add('input');input.type='file';input.multiple=true;input.accept='.json';
 input.onchange=async()=>{
  const files=Array.from(input.files);input.disabled=true;
  try{
   const items=[];
   for(const f of files){
    if(f.size>10000000)throw Error();
    const x=JSON.parse(await f.text());
    if(x?.format==='st13-backup'&&Array.isArray(x.sessions))items.push(...x.sessions);else items.push(x)
   }
   const old=db.size;db=merge(db,items);draw('ثبت تازه '+fmt(db.size-old)+' | تکراری '+fmt(items.length-db.size+old))
  }catch{draw('ورود گروه لغو شد. ساختار فایل یا تداخل شناسه را بررسی کنید.')}
 };
 button('پشتیبان خصوصی کل بانک',()=>download({format:'st13-backup',sessions:[...db.values()]},'private.st13.json'),true);
 button('پاک کردن حافظه',()=>{if(confirm('کل حافظه این صفحه پاک شود؟')){db.clear();draw()}});
 if(note)add('aside',note);
 if(!db.size){add('article','بانک خالی است. فقط فایل نتیجه پایلوت نسخه ۱۳ قابل ورود است. فایل تمرینی یا ادامه نسخه قبلی پذیرفته نمی‌شود.');return}
 const filter=add('select');filter.setAttribute('aria-label','زبان');
 for(const [v,t] of [['all','هر دو زبان'],['fa','فارسی'],['en','انگلیسی']])add('option',t,filter).value=v;
 filter.value=lang;filter.onchange=()=>{lang=filter.value;draw()};
 button(clean?'بازگشت به همه':'فقط بدون پرچم',()=>{clean=!clean;draw()});
 const all=[...db.values()].filter(x=>lang==='all'||x.lang===lang).sort((a,b)=>a.id.localeCompare(b.id)).map(metrics);
 const data=all.filter(x=>!clean||!x.flag);
 const row=add('div');row.className='row';
 const stat=(t,n)=>{const a=add('div',t,row);a.className='stat';add('b',n,a)};
 stat('نشست منتخب',fmt(data.length));stat('پرچم در زبان منتخب',fmt(all.filter(x=>x.flag).length));
 stat('میانه زمان به دقیقه',fmt(median(data.map(x=>x.min))));
 stat('میانه پاسخ اول، میلی‌ثانیه',fmt(median(data.map(x=>x.rt).filter(x=>x!==null))));
 if(!data.length)return;
 const agg=k=>mean(data.map(x=>x[k])),flat=k=>data.flatMap(x=>x[k]);
 const ci=interval(data.map(x=>x.effect));
 add('h2','تغییر پاسخ مثبت پس از حدس مثبت در مقایسه با حدس منفی');
 add('article',pp(agg('effect'))+' واحد درصد  |  '+(ci?'بازه بازنمونه‌گیری ۹۵ درصدی از '+pp(ci[0])+' تا '+pp(ci[1]):'کمتر از پنج نشست')+'\nحدود حساسیت به رد پاسخ از '+pp(agg('lower'))+' تا '+pp(agg('upper'))+' واحد درصد');
 add('small','شاخص اصلی، تغییر فراوانی بله است. نمی‌دانم و رد پاسخ بله محسوب نمی‌شوند. حدود حساسیت همه حالت‌های ممکن برای پاسخ ردشده را در نظر می‌گیرد. نشست‌های یک نفر ممکن است تکراری باشند.');
 add('small','رد پاسخ در حدس مثبت '+pct(agg('skipPlus')/8)+' | حدس منفی '+pct(agg('skipMinus')/8));
 if(agg('upper')>agg('lower')&&agg('lower')<=0&&agg('upper')>=0)add('aside','با در نظر گرفتن پاسخ‌های ردشده، جهت اثر قطعی نیست.');
 add('h2','چند درصد از تصمیم‌های بله یا خیر عوض شدند؟');
 for(const [name,key] of [['بدون حدس','none'],['حدس مثبت','yes'],['حدس منفی','no']]){
  const n=mean(flat(key));add('small',name+'  '+pct(n));
  if(n!==null){const bar=add('progress');bar.max=1;bar.value=n;bar.setAttribute('aria-label',name)}
 }
 table(['سنجه','تعداد پاسخ معتبر','درصد'],[['صحت اول','before'],['صحت نهایی','after'],['صحت با اطمینان کم','low'],['صحت با اطمینان زیاد','high'],['تغییر بدون حدس','none'],['تغییر با حدس مثبت','yes'],['تغییر با حدس منفی','no']].map(([t,k])=>[t,fmt(flat(k).length),pct(mean(flat(k)))]));
 add('small','صحت و تغییر فقط بر اساس پاسخ‌های بله و خیر هستند. نشست با دست‌کم پنج پرسش سریع، سه پرسش با صفحه پنهان یا پنج پرسش رد شده، پرچم می‌گیرد. هیچ نشستی خودکار حذف نمی‌شود.');
 add('h2','بازبینی نشست‌ها');
 table(['شناسه کوتاه','زبان','دقیقه','سریع','پنهان','رد','تردید','بررسی'],data.map(x=>[x.id.slice(0,8),x.lang,...[x.min,x.fast,x.hidden,x.skip,x.unknown].map(fmt),x.flag?'لازم':'—']));
 const del=add('select');del.setAttribute('aria-label','شناسه حذف');data.forEach(x=>add('option',x.id,del).value=x.id);
 button('حذف از حافظه جاری',()=>{if(confirm('فقط از حافظه جاری حذف شود؟ نسخه‌های قبلی دست‌نخورده می‌مانند.')){db.delete(del.value);draw()}});
 if(data.length>=20)button('خروجی گروهی برای بازبینی',()=>download({version:'13.0',lang,clean,n:data.length,effect:agg('effect'),ci,lower:agg('lower'),upper:agg('upper')},'review.st13.json'))
}
draw()
