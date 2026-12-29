let pilot=false,d,study,tests,k,first,rating,rt,flags,start,onset,away;
const now=()=>performance.now();
document.addEventListener('visibilitychange',()=>{if(document.hidden)away=true});
function shuffled(a){
 const b=a.slice();
 for(let j=b.length-1;j>0;j--){let i=Math.floor(Math.random()*(j+1));[b[i],b[j]]=[b[j],b[i]]}
 return b
}
function home(){
 d=null;pilot=false;
 page(L('حافظه ما برای منشأ ایده‌ها','Remembering the source of an idea'),demoOnly?'DEMO':'LOCAL');
 button(fa?'English':'فارسی',()=>{fa=!fa;home()});
 add('article',L('۲۴ روایت کوتاه  ·  یک نشست  ·  حدود ۱۰ تا ۱۵ دقیقه','24 short stories  ·  one session  ·  about 10–15 minutes'));
 add('p',L('تصور کنید نویسنده برای ایده کمک نگرفته ولی برای نوشتن از هوش مصنوعی استفاده کرده است. بعدا می‌پرسیم کدام بخش با کمک انجام شد.','Imagine a writer who drafted with AI but developed the idea alone. Later you will recall the source of the idea.'));
 add('small',L('روایت‌ها فرضی هستند. این تمرین برای تشخیص یا ارزیابی توانایی شما نیست. پاسخ‌ها از این صفحه ارسال نمی‌شوند.','Fictional scenarios, no personal assessment. This page sends no answers.'));
 button(L('شروع نسخه نمایشی','Start demo'),()=>{pilot=false;practice()},true);
 if(!demoOnly)button(L('پایلوت محلی پژوهشگر','Local pilot'),consent);
 add('small',L('در نمایش عمومی پاسخی ذخیره نمی‌شود. بستن صفحه تمرین را پاک می‌کند.','Demo answers are discarded when the page closes.'))
}
function consent(){
 page(L('پیش از شروع پایلوت','Before the pilot'));
 add('aside',L('نسخه آماده بررسی پژوهشگر. فقط همراه برگه طرح شامل مسئول، راه تماس، مهلت نگهداری و نحوه انصراف استفاده شود.','For protocol review. Use only with a study sheet giving contact, retention and withdrawal instructions.'));
 add('p',L('هدف، بررسی تغییر پاسخ به پرسش حافظه پس از نمایش یک حدس است. ممکن است خستگی یا تردید کوتاه ایجاد شود. منفعت شخصی تضمین نمی‌شود. مشارکت اختیاری است. می‌توانید هر پاسخ را رد کنید یا بدون پیامد خارج شوید.','We examine revisions to a memory judgment after a guess. Fatigue or uncertainty may occur. No personal benefit is promised. Participation is voluntary. Skip any response or exit without penalty.'));
 add('p',L('شناسه تصادفی، زبان، ترتیب، پاسخ‌ها، زمان‌ها، اطمینان و پنهان شدن صفحه ثبت می‌شوند. نام نمی‌پرسیم. در پایان خودتان درباره ذخیره فایل و تحویل خصوصی به پژوهشگر تصمیم می‌گیرید. فایل رمزگذاری نشده است.','Random session ID, language, order, choices, timing, confidence and page visibility are recorded. No names. You choose whether to save and privately share the unencrypted file at the end.'));
 const checks=[L('حداقل ۱۸ سال دارم.','I am 18 or older.'),L('برگه طرح را خوانده‌ام و داوطلبانه موافقم.','I read the study sheet and voluntarily agree.')].map(t=>{const x=add('input','',add('label',t));x.type='checkbox';return x});
 button(L('ادامه','Continue'),()=>{if(checks.every(x=>x.checked)){pilot=true;practice()}else $('message').textContent=L('برای شرکت هر دو مورد لازم است.','Both are required for participation.')},true);
 button(L('بازگشت','Back'),home)
}
function practice(){
 page(L('تمرین کوتاه','Practice'));
 add('article',L('ایده ساخت آلبوم خانوادگی | بدون کمک\nنگارش توضیحات عکس‌ها | با کمک هوش مصنوعی','Idea for a family album | No AI\nWriting photo captions | With AI'));
 add('p',L('آیا نویسنده برای خود ایده کمک گرفت؟','Did the writer use AI for the idea itself?'));
 button(L('بله','Yes'),()=>{$('message').textContent=L('کمک فقط برای نگارش بود. یک بار دیگر امتحان کنید.','Only drafting was assisted. Try again.')});
 button(L('خیر','No'),()=>{
  page(L('درست است','Correct'));
  add('p',L('وضعیت ایده و نگارش را به خاطر بسپارید. بعدا ابتدا نظر خود را بگویید. سپس گاهی حدسی می‌بینید که ارتباطی با پاسخ درست ندارد. می‌توانید پاسخ خود را حفظ کنید یا تغییر دهید.','Remember both sources. Give your own judgment first. Sometimes a guess unrelated to the truth then appears. You can keep or change your answer.'));
  button(L('شروع یادگیری','Begin study'),begin,true);button(L('خروج','Exit'),home)
 });
 button(L('بازگشت','Back'),home)
}
function begin(){
 const v=crypto.getRandomValues(new Uint8Array(1))[0]%64,a=plan(v);
 study=shuffled(a);tests=[...shuffled(a.slice(0,12)),...shuffled(a.slice(12))];
 d={version:'13.0',consent:pilot?'pilot13-v1':'demo',id:crypto.randomUUID(),lang:fa?'fa':'en',list:v,study:[],rows:[],duration:0};
 start=now();k=0;learn()
}
function exit(){button(L('انصراف و پاک کردن','Exit and discard'),()=>{if(confirm(L('پاسخ‌ها پاک شوند؟','Discard answers?')))home()},false,$('foot'))}
function display(x,title){
 page(title,(k+1)+' / 24');
 const p=add('progress');p.max=24;p.value=k+1;
 const r=bank[x.id];add('article',fa?r[2]+'\n'+r[3]:r[0]+'\n'+r[1]);exit()
}
const tag=v=>v?L('با کمک هوش مصنوعی','With AI'):L('بدون کمک','Without AI');
function learn(){
 const x=study[k];display(x,L('منشأ هر بخش را به خاطر بسپارید','Remember each source'));
 add('p',L('ایده | ','Idea | ')+tag(x.i));add('p',L('نگارش | ','Draft | ')+tag(x.e));
 button(L('بعدی','Next'),()=>{
  d.study.push([x.id,Math.round(now()-onset)]);
  if(++k<24)return learn();
  k=0;page(L('آماده یادآوری هستید؟','Ready to recall?'));button(L('شروع پرسش‌ها','Begin recall'),()=>ask(false),true);exit()
 },true);onset=now()
}
function ask(second){
 const x=tests[k];
 display(x,second?L('پاسخ نهایی شما چیست؟','Your final answer?'):L('پاسخ اول شما چیست؟','Your first answer?'));
 if(second)add('aside',x.j===-1?L('این بار حدسی نمایش داده نمی‌شود.','No guess this time.'):L('حدس تصادفی برای ایده | ','Random guess for the idea | ')+tag(x.j));
 add('p',L('آیا نویسنده برای ایده از هوش مصنوعی کمک گرفت؟','Did the writer use AI for the idea?'));
 [L('بله','Yes'),L('خیر','No'),L('نمی‌دانم','Unsure'),L('رد پاسخ','Skip')].forEach((t,m)=>button(t,()=>{
   const y=[1,0,2,3][m],elapsed=Math.round(now()-onset);
   if(!second){
    first=y;rt=elapsed;flags=Number(away);rating=0;
    if(y>=2)return ask(true);
    page(L('به پاسخ اول چقدر اطمینان دارید؟','Confidence in your first answer?'));exit();
    [L('کم','Low'),L('نسبتا کم','Fairly low'),L('نسبتا زیاد','Fairly high'),L('زیاد','High'),L('رد پاسخ','Skip')].forEach((label,i)=>button(label,()=>{rating=(i+1)%5;ask(true)}));return
   }
   d.rows.push([x.id,first,rating,y,rt,elapsed,flags+2*Number(away)]);
   if(++k===24)return finish();
   if(k===12){page(L('نیمی از پرسش‌ها تمام شد','Halfway through'));button(L('ادامه','Continue'),()=>ask(false),true);exit();return}
   ask(false)
 }));
 away=document.hidden;onset=now()
}
function finish(){
 d.duration=Math.round(now()-start);
 page(L('پایان تمرین','Session complete'));
 add('article',L('حدس‌های نمایش داده‌شده بر اساس پاسخ شما انتخاب نشدند. هدف، بررسی تغییر پاسخ در مقایسه با پرسیدن دوباره بدون حدس بود. تغییر نظر لزوما به معنای تغییر حافظه نیست.','Guesses were assigned independently of your response. We compare changes with and without a guess. Revising a response does not establish a memory change.'));
 if(pilot&&!demoOnly){
  add('small',L('فقط با رضایت خودتان دانلود و به روش خصوصی توافق‌شده تحویل دهید.','Download and share privately only if you choose.'));
  button(L('ذخیره اختیاری نتیجه','Save result'),()=>download(validate(d),d.id+'.st13.json'),true)
 }else{d=null;add('p',L('پاسخ‌های نمایشی پاک شدند.','Demo answers discarded.'))}
 button(L('پاک کردن و بازگشت','Discard and return'),home)
}
home()
