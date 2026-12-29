"""Generate private dashboard and common validation code. Pass the private checkout directory."""
import sys
from pathlib import Path
src=Path(__file__).parent
dest=Path(sys.argv[1])
s=(src/'dashboard.html').read_text(encoding='utf8')
s=s.replace("connect-src 'none'","connect-src 'self'").replace('داده‌ها فقط در حافظه این صفحه می‌مانند. پیش از خروج از کل بانک نسخه پشتیبان بگیرید.','فقط فایل دارای رضایت ذخیره ابری را در بانک خصوصی ثبت کنید. هر بار حداکثر ۳۰ نشست.').replace('داشبورد پایلوت حافظه','بانک خصوصی پژوهش')
i=s.index('   const old=db.size;')
j=s.index(' if(note)',i)
s=s[:i]+"""   const merged=merge(db,items);
   if(items.some(x=>x.consent!=='pilot14-cloud')){draw('مجوز ثبت ابری وجود ندارد. از داشبورد آفلاین استفاده کنید.');return}
   const incoming=[...merged.values()].filter(x=>!db.has(x.id));
   if(incoming.length>30){draw('حداکثر ۳۰ نشست تازه در هر بار');return}
   if(!incoming.length){draw('این نشست‌ها قبلا ثبت شده‌اند.');return}
   if(!confirm('ثبت خصوصی '+fmt(incoming.length)+' نشست دارای مجوز در بانک ابری؟')){draw();return}
   await call('POST',incoming);await reloadData('نشست ثبت شد | '+fmt(incoming.length))
  }catch{await reloadData('ورود ناموفق یا وضعیت نامشخص. فهرست را بازبینی کنید.')}
 };
 button('دریافت پشتیبان خصوصی',()=>download({format:'st14-backup',sessions:[...db.values()]},'private.st14.json'),true);
 button('بازخوانی بانک',()=>reloadData());
"""+s[j:]
i=s.index(" button('حذف از حافظه")
s=s[:i]+" button('حذف نشست از بانک',()=>removeRecord(del.value));\n"+s[s.index(' if(data.length>=20)',i):]
s=s.replace('\ndraw()\n','\n'+(src/'cloud.js').read_text(encoding='utf8')+'\nreloadData()\n')
assert 'reloadData()' in s and 'fetch(' in s and 'pilot14-cloud' in s
(dest/'public/manager.html').write_text(s,encoding='utf8')
c=(src/'core.js').read_text(encoding='utf8')
(dest/'app/validation.js').write_text(c[c.index('function plan'):].replace('function validate','export function validate'),encoding='utf8')
