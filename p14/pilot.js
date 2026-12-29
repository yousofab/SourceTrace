let pilot=false,d,study,tests,k,first,rating,rt,flags,start,onset,away;
const now=()=>performance.now();
document.addEventListener('visibilitychange',()=>{if(document.hidden)away=true});
function shuffled(a){
 const b=a.slice();
 for(let j=b.length-1;j>0;j--){let i=Math.floor(Math.random()*(j+1));[b[i],b[j]]=[b[j],b[i]]}
 return b
}
let cloud=false;
function home(){
 d=null;pilot=false;cloud=false;
 page('',demoOnly?'14   /   DEMO':'14   /   LOCAL');
 const p=$('panel');p.replaceChildren();p.className='landing';
 const top=add('div','',p);top.className='top';
 add('strong',L('پژوهش حافظه و هوش مصنوعی','Memory and AI study'),top);
 button(fa?'English':'فارسی',()=>{fa=!fa;home()},false,top);
 const hero=add('div');hero.className='hero';
 const intro=add('div','',hero);
 const kicker=add('span',L('۲۴ روایت کوتاه   ·   حدود ۱۰ تا ۱۵ دقیقه','24 SHORT STORIES   /   10–15 MIN'),intro);
 if(!fa)kicker.className='eyebrow';
 add('h1',L('ایده از کجا آمد؟','Whose idea was it?'),intro);
 add('p',L('نویسنده‌ای ایده را خودش پیدا کرده و برای نوشتن از هوش مصنوعی کمک گرفته است. وقتی چند روایت را پشت سر هم می‌خوانیم، چقدر این دو را از هم تشخیص می‌دهیم؟','A writer comes up with an idea and asks AI to help draft it. After reading several stories, can you still tell who helped with what?'),intro);
 button(L('شروع نسخه نمایشی','Start demo'),()=>{pilot=false;practice()},true,intro);
 if(!demoOnly)button(L('پایلوت محلی پژوهشگر','Local pilot'),consent,false,intro);
 add('small',L('بدون ثبت‌نام. نسخه نمایشی پاسخ‌ها را ذخیره یا ارسال نمی‌کند.','No signup. The demo never saves or sends your answers.'),intro);
 const art=add('div','',hero);
 art.innerHTML=`<svg role="img" aria-label="${L('دو کارت برای ایده و نگارش','Two cards for idea and draft')}" viewBox="0 0 480 380" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="dots" width="17" height="17" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1" fill="#54928b"/></pattern></defs>
 <rect width="480" height="380" rx="32" fill="#123d41"/><rect x="18" y="18" width="444" height="344" rx="22" fill="url(#dots)" opacity=".55"/>
 <g fill="none" stroke="#83dfc3" opacity=".8"><circle cx="230" cy="193" r="150"/><circle cx="230" cy="193" r="160" stroke-dasharray="3 7"/></g>
 <g transform="translate(52 94) rotate(-12 90 104)"><rect width="177" height="219" rx="20" fill="#f3bd75"/><circle cx="87" cy="82" r="37" fill="none" stroke="#60391f" stroke-width="4"/><path d="M75 132h24m-20 10h16M87 117V87l-12-10m12 10 12-10" fill="none" stroke="#60391f" stroke-width="4" stroke-linecap="round"/><text x="88" y="190" font-family="${fa?'B Nazanin':'system-ui'}" text-anchor="middle" font-size="29" fill="#412c20">${L('ایده','Idea')}</text></g>
 <g transform="translate(250 54) rotate(10 90 104)"><rect width="177" height="219" rx="20" fill="#e1f3ea"/><path d="M45 51h86M45 74h66M45 97h74M45 120h42" stroke="#166359" fill="none" stroke-linecap="round" stroke-width="6"/><path d="M109 139l8-21 34-34 12 12-34 34z" fill="#166359"/><text x="88" y="190" text-anchor="middle" font-family="${fa?'B Nazanin':'system-ui'}" font-size="29" fill="#123d41">${L('نگارش','Draft')}</text></g>
 <circle cx="242" cy="191" r="32" fill="#123d41" stroke="#9be5cb" stroke-width="2"/><text x="242" y="204" text-anchor="middle" font-family="serif" font-size="40" fill="#fff">?</text></svg>`;
 const grid=add('div');grid.className='steps';
 for(const [i,[title,body]] of [
 [L('روایت‌ها را بخوانید','Read the stories'),L('در هر روایت، نقش هوش مصنوعی در ایده و نگارش جداگانه مشخص می‌شود.','Each story separates help with an idea from help writing it.')],
 [L('از حافظه پاسخ دهید','Recall the source'),L('به یاد بیاورید نویسنده برای ایده کمک گرفت یا نه. سپس میزان اطمینان خود را انتخاب کنید.','Recall whether AI helped with the idea, then rate your confidence.')],
 [L('دوباره تصمیم بگیرید','Decide again'),L('گاهی یک حدس تصادفی می‌بینید. می‌توانید پاسخ را حفظ کنید، تغییر دهید یا از آن بگذرید.','Sometimes a random guess appears. Keep your answer, revise it or skip.')]
 ].entries()){
  const box=add('div','',grid);add('div','0'+(i+1),box).className='eyebrow';add('h2',title,box);add('p',body,box)
 }
 for(const [q,a] of [
 [L('این تمرین چه چیزی را می‌سنجد؟','What does this measure?'),L('تغییر پاسخ درباره منشأ ایده را با تکرار پرسش بدون حدس مقایسه می‌کنیم. روایت‌ها فرضی هستند. این تمرین برای تشخیص فردی یا سنجش هوش طراحی نشده است.','We compare answer revisions after a guess with revisions after repetition alone. The scenarios are fictional. This is not a diagnostic or intelligence test.')],
 [L('چه اطلاعاتی باقی می‌ماند؟','What gets stored?'),L('در نمایش عمومی پاسخی به پژوهشگر نمی‌رسد. میزبان سایت ممکن است اطلاعات معمول درخواست وب را ثبت کند. بستن صفحه به تمرین پایان می‌دهد.','No demo responses reach the researcher. The host may log ordinary web requests. Closing this page ends the session.')]
 ]){
  const box=add('details');add('summary',q,box);add('p',a,box)
 }
 const link=add('a',L('روش پژوهش و کد در گیت‌هاب','Study methods and code on GitHub'));link.href='https://github.com/yousofab/SourceTrace/tree/main/p14';
}
function consent(){
 page(L('پیش از شروع پایلوت','Before the pilot'));
 add('aside',L('نسخه آماده بررسی پژوهشگر. فقط همراه برگه طرح شامل مسئول، راه تماس، مهلت نگهداری و نحوه انصراف استفاده شود.','For protocol review. Use only with a study sheet giving contact, retention and withdrawal instructions.'));
 add('p',L('هدف، بررسی تغییر پاسخ به پرسش حافظه پس از نمایش یک حدس است. ممکن است خستگی یا تردید کوتاه ایجاد شود. منفعت شخصی تضمین نمی‌شود. مشارکت اختیاری است. می‌توانید هر پاسخ را رد کنید یا بدون پیامد خارج شوید.','We examine revisions to a memory judgment after a guess. Fatigue or uncertainty may occur. No personal benefit is promised. Participation is voluntary. Skip any response or exit without penalty.'));
 add('p',L('شناسه تصادفی، زبان، ترتیب، پاسخ‌ها، زمان‌ها، اطمینان و پنهان شدن صفحه ثبت می‌شوند. نام نمی‌پرسیم. در پایان خودتان درباره ذخیره فایل و تحویل خصوصی به پژوهشگر تصمیم می‌گیرید. فایل رمزگذاری نشده است.','Random session ID, language, order, choices, timing, confidence and page visibility are recorded. No names. You choose whether to save and privately share the unencrypted file at the end.'));
 const checks=[L('حداقل ۱۸ سال دارم.','I am 18 or older.'),L('برگه طرح را خوانده‌ام و داوطلبانه موافقم.','I read the study sheet and voluntarily agree.')].map(t=>{const x=add('input','',add('label',t));x.type='checkbox';return x});
 const opt=add('input','',add('label',L('اختیاری | اگر فایل را تحویل دادم، اجازه می‌دهم پژوهشگر آن را در بانک ابری خصوصی معرفی‌شده در برگه طرح ذخیره کند.','Optional | If I share my file, the researcher may store it in the private cloud registry described in the study sheet.')));opt.type='checkbox';
 button(L('ادامه','Continue'),()=>{if(checks.every(x=>x.checked)){cloud=!!opt.checked;pilot=true;practice()}else $('message').textContent=L('برای شرکت هر دو مورد لازم است.','Both are required for participation.')},true);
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
 d={version:'14.0',consent:pilot?(cloud?'pilot14-cloud':'pilot14-v1'):'demo',id:crypto.randomUUID(),lang:fa?'fa':'en',list:v,study:[],rows:[],duration:0};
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
  add('small',cloud?L('مجوز بانک خصوصی فعال است. این صفحه فایل را ارسال نمی‌کند.','Private registry permitted. No automatic transfer.'):L('مجوز ثبت ابری نداده‌اید.','Local storage only.'));add('small',L('فقط با رضایت خودتان دانلود و به روش خصوصی توافق‌شده تحویل دهید.','Download and share privately only if you choose.'));
  button(L('ذخیره اختیاری نتیجه','Save result'),()=>download(validate(d),d.id+'.st14.json'),true)
 }else{d=null;add('p',L('پاسخ‌های نمایشی پاک شدند.','Demo answers discarded.'))}
 button(L('پاک کردن و بازگشت','Discard and return'),home)
}
home()
