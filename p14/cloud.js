async function call(method='GET',body){
 const res=await fetch('/api/records',{method,headers:{'Content-Type':'application/json','X-SourceTrace':'14'},body:body?JSON.stringify(body):undefined,cache:'no-store',redirect:'error'});
 if(!res.ok)throw Error('unavailable');
 return res.json()
}
async function reloadData(note=''){
 try{db=merge(new Map(),await call());draw(note)}
 catch{page('اتصال به بانک برقرار نشد');add('p','دسترسی حساب و اتصال را بررسی کنید.');button('تلاش دوباره',()=>location.reload())}
}
async function removeRecord(id){
 if(!confirm('نشست '+id+' از بانک خصوصی حذف شود؟ حذف از پشتیبان‌های قبلی جداگانه انجام می‌شود.'))return;
 try{await call('DELETE',{id});await reloadData('نشست از بانک حذف شد.')}
 catch{await reloadData('وضعیت حذف را بررسی کنید.')}
}
