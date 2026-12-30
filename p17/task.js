const rand=n=>Math.floor(crypto.getRandomValues(new Uint32Array(1))[0]/4294967296*n);
function shuffle(seq){
 const a=seq.slice();
 for(let i=a.length-1;i>0;i--){const j=rand(i+1);[a[i],a[j]]=[a[j],a[i]]}
 return a
}
function schedule(){
 const ids=shuffle(bank.map((r,i)=>i)),positions=Array.from({length:4},()=>shuffle([0,0,0,1,1,1]));
 return shuffle(Array.from({length:24},(_,k)=>{
  const truth=k%3,other=(truth+1+Math.floor(k/3)%2)%3;
  return {id:ids[k],arm:Math.floor(k/6),truth,other,pos:positions[Math.floor(k/6)][k%6]}
 }))
}
const label=i=>[L('نویسنده','Writer'),L('همکار','Colleague'),L('هوش مصنوعی','AI')][i];
let list,rows,events,zero,k,run=0,hidden=false;
document.addEventListener('visibilitychange',()=>{if(document.hidden)hidden=true});
function home(){
 run++;list=[];rows=[];events=[];
 page(L('ایده را چه کسی پیشنهاد داد؟','Who proposed the idea?'),'17  /  REVIEW');
 button(fa?'English':'فارسی',()=>{fa=!fa;home()});
 add('article',L('۲۴ ایده را به منبعشان وصل کنید. بعد از مرور چند حدس، منبع اصلی را از بین دو گزینه پیدا کنید.','Learn 24 idea sources. After reviewing guesses, identify each original source from two options.'));
 add('p',L('فقط برای بررسی فنی با پاسخ ساختگی. حدس‌ها ساختگی و گمراه‌کننده هستند. هیچ پاسخی ارسال نمی‌شود. ذخیره روی دستگاه اختیاری است.','Dummy walkthrough only. Guesses are scripted and misleading. Nothing is sent. Local export is optional.'));
 button(L('شروع تمرین فنی','Start walkthrough'),()=>{list=schedule();zero=performance.now();k=0;card(0)},true)
}
function mark(type,x,at=performance.now()){
 events.push([Math.round(at-zero),type,x.id,x.arm])
}
function card(stage){
 const x=list[k],r=bank[x.id],token=++run;
 page([L('منبع ایده را به خاطر بسپارید','Remember the source'),L('مرور حدس‌ها','Review guesses'),L('منبع اصلی کدام بود؟','Which was the original source?')][stage],(stage+1)+' / 3   ·   '+(k+1)+' / 24');
 add('progress').max=24;$('panel').lastChild.value=k+1;
 add('article',fa?r[2]+'\n'+r[3]:r[0]+'\n'+r[1]);
 button(L('خروج و پاک کردن','Discard and exit'),home,false,$('foot'));
 const next=()=>{
  if(++k<24)return card(stage);
  if(stage===2)return finish();
  k=0;list=shuffle(list);page(stage?L('اکنون منبع اصلی را انتخاب کنید','Choose the original source'):L('اکنون کارت‌های حدس را ببینید','Review the guess cards'));
  add('p',stage?L('اول متن را بخوانید، سپس گزینه‌ها را باز کنید. زمان پاسخ از نمایش گزینه‌ها محاسبه می‌شود.','Read first, then reveal the options. Timing starts at option display.'):L('این کارت‌ها منبع معتبر نیستند.','These cards are not reliable sources.'));
  button(L('ادامه','Continue'),()=>card(stage+1),true)
 };
 if(stage<2){
  add('aside',stage?(x.arm%2?L('حدس | ','Guess | ')+label(x.other):L('بدون حدس','No guess')):label(x.truth));
  mark(stage?'cue':'study',x);button(L('بعدی','Next'),next,true);return
 }
 const reveal=button(L('نمایش گزینه‌ها','Reveal choices'),()=>{
  reveal.disabled=true;hidden=document.hidden;
  const options=[x.truth,x.arm<2?x.other:3-x.truth-x.other];
  if(x.pos)options.reverse();
  let start,locked=false;
  const controls=[...options.map(label),L('نمی‌دانم','Unsure'),L('رد پاسخ','Skip')].map((t,i)=>{
   const b=button(t,()=>{
    if(locked||start===undefined||token!==run)return;
    const end=performance.now();locked=true;
    rows.push({...x,answer:i<2?options[i]:i+1,ms:Math.round(end-start),hidden});
    mark('response',x,end);next()
   });b.disabled=true;return b
  });
  requestAnimationFrame(()=>{if(token!==run)return;start=performance.now();mark('options',x,start);controls.forEach(b=>b.disabled=false)})
 })
}
function finish(){
 run++;page(L('پایان بررسی فنی','Walkthrough complete'),'17 / 24');
 add('article',L('در نیمی از کارت‌ها حدس نادرست بود. در بعضی پرسش‌ها آن گزینه حذف شد تا تاثیر حضور آن را بررسی کنیم.','Half the cards carried an incorrect guess. Some tests removed that option to examine its influence.'));
 add('p',L('زمان‌ها تقریبی هستند. این تمرین برای ارزیابی فرد نیست.','Timings are approximate. No individual evaluation.'));
 button(L('ذخیره اختیاری فایل محلی','Export locally'),()=>download({version:'17-review',lang:fa?'fa':'en',rows,events},'review-'+crypto.randomUUID()+'.st17.json'),true);
 button(L('پاک کردن و بازگشت','Discard and return'),home)
}
home()
