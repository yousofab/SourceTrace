const rand=n=>Math.floor(crypto.getRandomValues(new Uint32Array(1))[0]/4294967296*n);
function shuffle(seq){
 const a=seq.slice();
 for(let i=a.length-1;i>0;i--){const j=rand(i+1);[a[i],a[j]]=[a[j],a[i]]}
 return a
}
const bits=n=>shuffle(Array.from({length:n},(_,i)=>i%2));
function schedule(mode){
 if(mode==='words'){
  const pos=[bits(24),bits(24)];
  return shuffle(words.map((_,i)=>i)).map((id,i)=>({id,block:0,truth:+(i<24),pos:pos[+(i<24)].pop()}))
 }
 const pool=shuffle(bank.map((_,i)=>i)),out=[];
 const counts=mode==='balanced'?Array(9).fill(6):[4,4,6,8,8,4,8,8,4];
 function cell(cue,probe,n){
  const pos=bits(n),loc=bits(n),names=shuffle([0,1,2]),offset=rand(2);
  for(let i=0;i<n;i++){
   const block=i%2;
   // For four slots, represent all three truths and all three distractors.
   const truth=names[n===4?[0,1,2,0][i]:Math.floor(i/2)%3];
   const other=(truth+1+(((n===4?+(i===3):block)+offset)%2))%3;
   out.push({id:pool.pop(),block,cue,probe,truth,other,pos:pos.pop(),loc:loc.pop(),filler:false})
  }
 }
 counts.forEach((n,j)=>cell(Math.floor(j/3),j%3,n));
 // Three correct fillers per label, three per block.
 const order=shuffle([1,2]),pos=bits(6),loc=bits(6);
 for(let c=0;c<2;c++){
  const names=shuffle([0,1,2]);
  for(let j=0;j<3;j++){
   const truth=names[j];
   out.push({id:pool.pop(),block:(c+j)%2,cue:order[c],probe:0,truth,other:(truth+1+rand(2))%3,pos:pos.pop(),loc:loc.pop(),filler:true})
  }
 }
 return out
}
const origin=i=>[L('گروه الف','Group A'),L('گروه ب','Group B'),L('گروه پ','Group C')][i];
let mode,plan19,rows,events,zero,token=0,hidden=false;
document.addEventListener('visibilitychange',()=>{if(document.hidden)hidden=true});
window.addEventListener('blur',()=>{hidden=true});
function home(){
 token++;rows=[];events=[];plan19=[];
 page(L('ایده را کجا و از چه گروهی دیدید؟','Where did the idea appear, and who proposed it?'),'19   /   OFFLINE');
 $('panel').className='welcome';
 add('p',L('کارت‌ها را مرور کنید. در آزمون هر ایده فقط یک بار درباره گروه یا جای آن پرسش می‌بینید.','Review the cards. Each idea is tested once, either for its group or its position.')).className='lead';
 const paths=add('div');paths.className='paths';
 const menus=[
 ['balanced','متعادل','Balanced','هر سه نوع پرسش به یک اندازه تکرار می‌شوند.','Equal weight for all nine conditions.'],
 ['focused','تمرکز بر برچسب','Label focus','برای سنجش اثر برچسب هوش مصنوعی، پرسش‌های گروه بیشترند.','More group probes to estimate the AI label effect.'],
 ['words','بازشناسی واژه','Word recognition','آزمون جداگانه با ۲۴ واژه آشنا و ۲۴ واژه تازه.','Separate rehearsal with 24 studied and 24 new words.']];
 menus.forEach(([m,title,en,desc,eng],i)=>{
  const box=add('div','',paths);
  add('span',String(i+1).padStart(2,'0')+' / '+(i===2?'24 + 48':'2 × 30'),box).dir='ltr';
  add('h2',L(title,en),box);add('p',L(desc,eng),box);
  button(L('راهنما و شروع','Instructions'),()=>intro(m),i===0,box)
 });
 add('p',L('فقط برای تمرین فنی با پاسخ ساختگی. این برنامه به شبکه وصل نمی‌شود و امواج مغزی را ثبت نمی‌کند.','Technical rehearsal with dummy responses only. No network or EEG recording.')).className='note';
 const lang=button(L('English','فارسی'),()=>{fa=!fa;home()});if(!fa)lang.className='toggle'
}
function exitBtn(){button(L('خروج و پاک کردن','Discard and exit'),home,false,$('foot'))}
function intro(m){
 mode=m;page(L('راهنمای تمرین','Walkthrough instructions'),'19   /   '+m.toUpperCase());
 add('p',m==='words'?L('واژه‌ها را به خاطر بسپارید. سپس مشخص کنید کدام واژه را در همین تمرین دیده‌اید.','Remember the words. Then judge whether each was shown during this exercise.'):
 L('هر ایده در یکی از دو کادر بالا یا پایین است. جای ایده و گروه آن را به خاطر بسپارید. در هر بخش ابتدا ۳۰ ایده، سپس حدس‌ها و بعد آزمون را می‌بینید. حدس‌ها و نام مشاور از پیش تعیین شده‌اند و ممکن است اشتباه باشند.','Learn the upper or lower slot and group of each idea. Each block contains 30 ideas, a review and a test. Advice and advisor labels are scripted and can be wrong.'));
 add('p',L('پس از خواندن پرسش، گزینه‌ها را باز کنید. زمان پاسخ از نمایش گزینه‌ها محاسبه می‌شود. در پایان می‌توانید فایل را روی دستگاه خود ذخیره کنید.','Read the question before revealing the choices. Timing begins at reveal. Local export is optional at the end.'));
 button(L('شروع تمرین فنی','Start rehearsal'),()=>{zero=performance.now();plan19=schedule(mode);stage(0,0)},true);exitBtn()
}
function stage(block,phase){
 const word=mode==='words';
 const list=shuffle(plan19.filter(x=>x.block===block&&(!word||phase===2||x.truth===1)));
 function card(k){
  if(k===list.length){
   if(phase===2&&(word||block===1))return finish();
   const next=phase===2?0:(word?2:phase+1);
   page(next===0?L('بخش دوم','Second block'):next===1?L('مرور حدس‌ها','Review suggestions'):L('آزمون حافظه','Memory test'),'19   /   PAUSE');
   add('p',L('هر زمان آماده بودید ادامه دهید.','Continue when ready.'));
   button(L('ادامه','Continue'),()=>stage(phase===2?1:block,next),true);exitBtn();return
  }
  const x=list[k],serial=++token;
  const title=phase===0?(word?L('واژه را به خاطر بسپارید','Remember this word'):L('گروه و جای ایده را به خاطر بسپارید','Remember the group and slot')):phase===1?L('مرور حدس','Review suggestion'):word?L('این واژه را دیده بودید؟','Did you see this word?'):x.probe===2?L('ایده در کدام کادر بود؟','Which slot held the idea?'):L('ایده از کدام گروه بود؟','Which group proposed it?');
  page(title,(word?'WORDS':'BLOCK '+(1+block))+'   /   '+(k+1)+' · '+list.length);
  $('panel').firstChild.className='trial';
  const prog=add('progress');prog.max=list.length;prog.value=k+1;
  hidden=document.hidden;
  const content=word?words[x.id][+fa]:bank[x.id][fa?3:1];
  if(!word&&phase===0){
   const area=add('div');area.className='stage';
   for(let j=0;j<2;j++)add('div',x.loc===j?content:'',area).className='slot'+(x.loc===j?' active':'');
   add('div',origin(x.truth)).className='prompt'
  }else{
   add('div',content).className='neutral';
   if(phase===1)add('div',x.cue===0?L('حدسی ثبت نشده است','No suggestion'):
      (x.cue===1?L('حدس بی‌نام','Anonymous guess'):L('حدس هوش مصنوعی','AI guess'))+'  ·  '+origin(x.filler?x.truth:x.other)).className='prompt'
  }
  exitBtn();
  const mark=(code,t=performance.now())=>events.push([Math.round(t-zero),code,x.id,hidden]);
  const next=()=>{if(token===serial)card(k+1)};
  const code=word?(phase===0?60:61+x.truth):phase===0?10:phase===1?20+x.cue:30+x.probe;
  const b=button(phase===2?L('نمایش گزینه‌ها','Reveal choices'):L('بعدی','Next'),()=>{
   if(serial!==token||b.disabled)return;
   b.disabled=true;
   if(phase!==2){mark(code+100);next();return}
   b.remove();
   const truth=word?x.truth:x.probe===2?x.loc:x.truth;
   const opts=[truth,word||x.probe===2?1-truth:x.probe===0?x.other:3-truth-x.other];
   const names=word?[L('تازه','New'),L('دیده بودم','Studied')]:x.probe===2?[L('بالا','Upper'),L('پایین','Lower')]:null;
   if(x.pos)opts.reverse();
   const zone=add('div');zone.className='actions';
   let at,locked=false;
   const buttons=[...opts,3,4].map(y=>{
    const z=button(y===3?L('نمی‌دانم','Unsure'):y===4?L('رد پاسخ','Skip'):names?names[y]:origin(y),()=>{
     if(serial!==token||locked||at===undefined)return;
     locked=true;const end=performance.now();mark(50,end);
     rows.push({...x,answer:y,ms:Math.round(end-at),hidden});next()
    },false,zone);
    z.disabled=true;return z
   });
   requestAnimationFrame(()=>{if(serial!==token)return;at=performance.now();mark(40,at);buttons.forEach(z=>z.disabled=false)})
  },true);
  b.disabled=true;
  requestAnimationFrame(()=>{if(serial===token){mark(code);b.disabled=false}})
 }
 card(0)
}
function finish(){
 token++;page(L('پایان تمرین','Rehearsal complete'),'19   /   LOCAL');
 add('p',mode==='words'?L('نیمی از واژه‌های آزمون تازه بودند.','Half the test words were new.'):L('در هر بخش از میان ۲۱ حدس، ۱۸ حدس نادرست بود. در بعضی پرسش‌ها گزینه پیشنهادشده حذف شد. هیچ مشاور زنده‌ای در کار نبود.','Each block contained 18 incorrect suggestions among 21 guesses. Some tests removed the suggested alternative. There was no live advisor.'));
 add('p',L('نتیجه فردی محاسبه نمی‌شود. فایل اختیاری شامل پاسخ‌ها و زمان‌های نسبی است. آن را عمومی نکنید.','No personal score. Optional files contain responses and relative times. Keep them private.'));
 button(L('ذخیره روی دستگاه','Save locally'),()=>download({version:'19-review',mode,lang:fa?'fa':'en',rows,events},'review-'+crypto.randomUUID()+'.st19.json'),true);
 button(L('پاک کردن و بازگشت','Discard and return'),home)
}
home()
