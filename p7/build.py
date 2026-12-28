"""Generate the v7 standalone runner from the frozen v6 file."""
from pathlib import Path
root=Path(__file__).parent
page=(root.parent/'p6/index.html').read_text(encoding='utf8')
start=page.index('function plan(')
end=page.index('function queue(',start)
page=page[:start]+"""function plan(v){
 if(!Number.isInteger(v)||v<0||v>255)throw Error('list');
 const rot=v%4,arm=(v>>2)%16,flip=v>>6;
 const list=[];
 for(let d=0;d<8;d++){
   const ids=shuffle(Array.from({length:8},(_,i)=>8*d+i),2071+733*d);
   const ft=(d%4)^(arm>>2), r=d>>2;
   const pair=ft^(r*3)^flip;
   const cues={F:ft&1,T:ft>>1,J:pair&1,order:pair>>1,K:(r+rot+d)%3};
   for(let j=0;j<4;j++){
     const w=j^(arm&3);
     list.push({id:ids[(j+2*rot)%8],I:w&1,E:w>>1,...cues,old:1})
   }
   list.push({id:ids[(4+2*rot+(arm&3))%8],...cues,old:0})
 }
 return list
}
"""+page[end:]
start=page.index('function display(')
end=page.index('function home(',start)
page=page[:start]+"""function display(x){
 const [g,a]=parts(x);
 const pair=x.J?[a,g]:[g,a];
 if(!x.F)return pair.join(['  ·  ','  /  ','  |  '][x.K]);
 const en=[
   ['To '+g+', we could '+a+'.','We could '+a+' to '+g+'.'],
   ['One way to '+g+' is to '+a+'.','We can '+a+' in order to '+g+'.'],
   ['Goal: '+g+'. Proposed action: '+a+'.','Proposed action: '+a+'. Goal: '+g+'.']
 ];
 const persian=[
   ['برای '+g+'، '+a+' پیشنهاد می‌شود.',a+' راهی برای '+g+' است.'],
   ['یکی از راه‌های '+g+'، '+a+' است.',a+' با هدف '+g+' پیشنهاد می‌شود.'],
   ['هدف: '+g+'؛ اقدام پیشنهادی: '+a+'.','اقدام پیشنهادی: '+a+'؛ هدف: '+g+'.']
 ];
 return (fa?persian:en)[x.K][x.J]
}
"""+page[end:]
for a,b in [('6.0','7.0'),('ST6-','ST7-'),(' / 06',' / 07'),('· 06','· 07'),('۱۲۷','۲۵۵'),('127','255')]:
    head,body=page.split('</style>',1)
    page=head.replace('· 06','· 07')+'</style>'+body.replace(a,b)
page=page.replace("let code=el('input','');","el('small',L('اجرای کامل شامل ۳۲ تمرین نگارش و دو آزمون ۲۰ موردی است. ذخیره فقط موارد کامل را حفظ می‌کند.','Full session includes 32 writing tasks and two 20-item tests. Checkpoints retain finished trials only.'));el('br','');let code=el('input','');")
(root/'index.html').write_text(page,encoding='utf8')
