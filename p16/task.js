let code='',visit,items,rows,k;
const shuffle=a=>{
 a=a.slice();
 for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}
 return a
};
function clear(){visit=null;items=[];rows=[];code='';home()}
async function send(action,fields){
 const r=await fetch('/visit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code,action,...fields}),signal:AbortSignal.timeout(15000)});
 if(!r.ok)throw Error();return r.json()
}
function run(label,fn){
 const b=button(label,async()=>{
  const buttons=document.querySelectorAll('button');buttons.forEach(x=>x.disabled=true);
  try{await fn()}catch{$('message').textContent=L('نتیجه تایید نشد. کد، زمان و اتصال را بررسی کنید. برای بررسی ثبت، دوباره وارد شوید.','Unconfirmed. Check code, time and connection. Reopen to check status.')}
  finally{buttons.forEach(x=>x.disabled=false)}
 },true);return b
}
function home(){
 page(L('یک ایده، سه نوبت یادآوری','One idea, three visits'),'16 / REVIEW');
 button(fa?'English':'فارسی',()=>{fa=!fa;home()});
 add('p',L('نسخه آزمایشی برای بررسی با پاسخ ساختگی. کد خصوصی را در هر سه نوبت نگه دارید.','Review build for dummy data. Keep your private code for all visits.'));
 const t=add('input');t.placeholder=L('کد خصوصی','Private code');t.type='password';t.autocomplete='off';t.dir='ltr';t.style.maxWidth='100%';
 run(L('ورود به نوبت','Open visit'),async()=>{
  code=t.value.trim();visit=await send('open');
  if(visit.wave===null)return receipt(visit.base,visit.done);
  if(visit.lang)fa=visit.lang==='fa';
  consent()
 });
 run(L('حذف همه نوبت‌ها','Erase all visits'),async()=>{
  if(!confirm(L('همه داده‌های این کد برای همیشه حذف شوند؟','Permanently delete all visits for this code?')))return;
  code=t.value.trim();await send('withdraw',{confirm:true});clear();$('message').textContent=L('حذف شد.','Deleted.')
 })
}
function receipt(base,done){
 clear();page(done?L('پیگیری تمام شد','Follow-up complete'):L('زمان پیگیری','Return windows'),'16');
 if(!done)for(const [a,b] of [[20,28],[144,192]])add('article',[a,b].map(h=>new Date(base+h*3600000).toLocaleString(fa?'fa-IR':'en-US')).join(L(' تا ',' to ')));
 add('p',L('برای حذف داده‌ها کد خصوصی را نگه دارید.','Keep your code for withdrawal.'));button(L('خروج','Exit'),clear)
}
function consent(){
 page(L('پیش از شروع','Before starting'),'16 / D'+visit.wave);
 add('article',L('هدف، بررسی یادآوری منبع ایده است. روز نخست ۲۴ روایت، یک روز بعد ۱۲ و یک هفته بعد ۲۴ پرسش داریم. حدس‌ها تصادفی هستند. نقش هم‌گروه فرضی است.','We study source recall with 24 stories at baseline, 12 probes after a day and 24 after a week. Guesses are random. Any peer role is fictional.'));
 add('p',L('ممکن است خسته شوید. می‌توانید رد کنید یا از نوبت خارج شوید. با تایید پایان، پاسخ، اطمینان، زبان، شرایط و زمان ثبت با کد به بانک پژوهش می‌رود. هر دارنده کد می‌تواند ثبت یا حذف کند.','Fatigue is possible. Skip or exit freely. On final confirmation choices, confidence, language, conditions and submission time go to the study server under your code. Anyone with the code can submit or delete.'));
 const c=add('input','',add('label',L('۱۸ سال یا بیشتر دارم، برگه طرح را خواندم و داوطلبانه موافقم.','I am 18+, read the study sheet and voluntarily agree.')));c.type='checkbox';
 button(L('شروع','Begin'),()=>{
  if(!c.checked){$('message').textContent=L('رضایت لازم است.','Consent required.');return}
  k=0;rows=[];items=shuffle(visit.items);
  if(visit.wave===0)learn();else ask()
 },true);exit()
}
function exit(){button(L('خروج بدون ثبت این نوبت','Discard this visit'),clear,false,$('foot'))}
function show(title){
 const x=items[k],r=bank[x.id??x];page(title,(k+1)+' / '+items.length);exit();
 add('article',fa?r[2]+'\n'+r[3]:r[0]+'\n'+r[1]);return x
}
const tag=v=>v?L('با کمک هوش مصنوعی','With AI'):L('بدون کمک','Without AI');
function learn(){
 const x=show(L('منبع هر بخش را به خاطر بسپارید','Remember each source'));
 add('p',L('ایده | ','Idea | ')+tag(x.i));add('p',L('نگارش | ','Draft | ')+tag(x.e));
 button(L('بعدی','Next'),()=>{if(++k<24)learn();else{k=0;items=shuffle(items);ask()}},true)
}
function ask(second=false){
 const x=show(second?L('پاسخ نهایی','Final answer'):L('یادآوری روایت اصلی','Recall the original story'));
 if(second)add('aside',x.j<0?L('بدون حدس','No guess'):(visit.frame?L('حدس تصادفی هم‌گروه شبیه‌سازی‌شده | ','Random simulated peer guess | '):L('حدس تصادفی | ','Random guess | '))+tag(x.j));
 add('p',L('آیا نویسنده برای ایده کمک هوش مصنوعی گرفت؟','Did the writer use AI for the idea?'));
 [L('خیر','No'),L('بله','Yes'),L('نمی‌دانم','Unsure'),L('رد پاسخ','Skip')].forEach((t,a)=>button(t,()=>{
  if(second){rows[k].push(a);return advance()}
  rows.push([x.id??x,a,0]);
  const after=()=>visit.wave?advance():ask(true);
  if(a>=2)return after();
  page(L('چقدر اطمینان دارید؟','How confident are you?'));exit();
  [L('کم','Low'),L('نسبتا کم','Fairly low'),L('نسبتا زیاد','Fairly high'),L('زیاد','High'),L('رد پاسخ','Skip')].forEach((z,i)=>button(z,()=>{rows[k][2]=(i+1)%5;after()}))
 }))
}
function advance(){
 if(++k<items.length)return ask();
 if(visit.wave===7){k=0;return attribution()}
 finish()
}
function attribution(){
 show(L('حالا فقط حدس روز نخست را به یاد بیاورید','Now recall only the original guess'));
 [L('حدس بدون کمک','Guess was no AI'),L('حدس با کمک','Guess was AI'),L('حدسی نبود','No guess'),L('نمی‌دانم','Unsure'),L('رد پاسخ','Skip')].forEach((t,a)=>button(t,()=>{
  rows[k].push(a);if(++k<items.length)attribution();else finish()
 }))
}
function finish(){
 page(L('ثبت اختیاری','Optional submission'));
 add('p',L('حدس‌ها بر اساس واقعیت انتخاب نشده‌اند. این تمرین ارزیابی توانایی شما نیست.','Guesses were unrelated to truth. This is not an ability assessment.'));
 run(L('با ثبت این نوبت موافقم','I agree to submit this visit'),async()=>{
  const r=await send('save',{wave:visit.wave,lang:fa?'fa':'en',agree:true,rows});receipt(r.base,visit.wave===7)
 });exit()
}
home()
