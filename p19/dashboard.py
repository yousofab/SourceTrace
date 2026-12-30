"""Generate a network-free RTL reader for the aggregate design tables."""
import csv,json,re
from pathlib import Path
p=Path(__file__).resolve().parent
def table(name):
    with (p/(name+'.csv')).open(encoding='utf8') as f:return list(csv.DictReader(f))
fonts=''.join(re.findall(r'@font-face\{[^}]+\}',(p.parent/'p14/index.html').read_text(encoding='utf8')))
page="""<!doctype html><html dir="rtl" lang="fa"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; font-src data:; connect-src 'none'; base-uri 'none'">
<title>SourceTrace 19 | آزمایشگاه تحلیل حساسیت</title><style>FONTS
*{box-sizing:border-box}body{max-width:980px;margin:auto;padding:20px;background:#f6f5f0;color:#163740;font:23px/1.53 'B Nazanin',serif}header{font:600 16px system-ui;color:#03665d;letter-spacing:1.2px;border-bottom:1px solid #aebfb7;padding:14px 0}
h1,h2,p{margin:0 0 12px}h1{font-size:clamp(29px,4vw,44px);margin-top:22px}h2{font-size:1.26em}section{background:white;border:1px solid #d5dfd9;padding:clamp(14px,3vw,30px);margin:16px 0;border-radius:20px}
select{font:inherit;color:#054f4b;border:1px solid #8da7a3;border-radius:8px;background:#fbfcf8;padding:3px 10px;max-width:100%}label{display:inline-block;margin:0 0 10px 12px;max-width:100%}
.row{margin:12px 0}.labels{display:flex;flex-wrap:wrap;gap:6px 20px;align-items:baseline}.labels strong{min-width:145px}.track{overflow:hidden;display:flex;border-radius:6px;background:#e8ebea;height:17px}
i{display:block;background:#08776b}i+i{background:#bc482b}i+i+i{background:#ccd7da}
.note{font-size:.92em;color:#3d5a60;margin-top:16px}b{color:#006458}em{color:#a1371e;font-style:normal}
@media(max-width:500px){body{font-size:20px;padding:12px}.labels strong{width:100%}.labels{gap:1px 12px}}
</style>
<header dir="ltr">SourceTrace &nbsp; / &nbsp; 19 &nbsp; · &nbsp; DESIGN REVIEW</header>
<h1>چه زمانی مدل به اشتباه می‌افتد؟</h1>
<p>این صفحه نتایج شبیه‌سازی را نمایش می‌دهد. سناریو را تغییر دهید تا ببینید اثرهای مزاحم چگونه تصمیم مدل را عوض می‌کنند.</p>
<section><h2>۱. بازیابی الگوی مولد</h2>
<label>شرایط آزمون <select id="scenario">
<option value="original">جابه‌جایی دامنه مغزی به اندازه ۰٫۲۲</option>
<option value="clean">بدون جابه‌جایی مزاحم</option>
<option value="small">جابه‌جایی به اندازه ۰٫۱۳</option>
<option value="large">جابه‌جایی به اندازه ۰٫۳۱</option>
<option value="negative">جابه‌جایی منفی ۰٫۱۸</option>
<option value="combined">تغییر هم‌زمان دامنه و زمان پاسخ</option>
<option value="weak_context">ضعف ارتباط حافظه با جای کارت</option>
</select></label>
<div id="models" aria-live="polite"></div>
<p class="note">هر ردیف همان ۱۲ هزار گروه ۸۰ نفره را در یک سناریو خلاصه می‌کند. اندازه جابه‌جایی بر حسب انحراف معیار است. ستون خاکستری یعنی تصمیم قطعی گرفته نشد. در روش سوم، نتیجه اصلاح‌شده باید با نتیجه مبتنی بر انتخاب هم سازگار باشد.</p>
</section>
<section><h2>۲. آیا طرح برای اندازه اثر مورد نظر توان کافی دارد؟</h2>
<label>تعداد افراد <select id="count"><option value="32">۳۲</option><option value="80" selected>۸۰</option><option value="160">۱۶۰</option><option value="240">۲۴۰</option><option value="320">۳۲۰</option><option value="480">۴۸۰</option></select></label>
<label>اثر برچسب <select id="effect"><option value="0">صفر</option><option value="0.05">۵ واحد درصد</option><option value="0.1" selected>۱۰ واحد درصد</option></select></label>
<div id="power" aria-live="polite"></div>
<p class="note">برای هر حالت ۲۰۰۰ گروه شبیه‌سازی شده است. با انتخاب اثر صفر، نرخ مثبت کاذب را می‌بینید. دو طرح تعداد کارت یکسان دارند و در تعداد تکرار هر پرسش فرق می‌کنند. این اعداد اثر تفاوت بین آیتم‌ها یا ریزش افراد را پوشش نمی‌دهند.</p>
</section>
<section><h2>۳. کنترل با داده واقعی مرحله ۱۸</h2>
<p>در ۵۰۰۰ تخصیص تصادفی برای هر طرح روی داده ۲۷ نفر، نرخ مثبت کاذب برای طرح متعادل ۴٫۶ درصد و برای طرح متمرکز ۵٫۰۸ درصد بود. در آزمایش اصلی این افراد هیچ برچسب مشاوری وجود نداشت.</p>
<p class="note">وقتی دو علت دقیقا همان پاسخ، زمان و دامنه مغزی را می‌سازند، حتی توافق مدل‌ها نمی‌تواند علت واقعی را معلوم کند.</p></section>
<script>
const summary=SUMMARY,precision=PRECISION;
const get=id=>document.getElementById(id);
const fmt=x=>(100*Number(x)).toLocaleString('fa-IR',{maximumFractionDigits:2})+'٪';
function bar(values){return '<div class="track">'+values.map(v=>'<i style="width:'+100*v+'%"></i>').join('')+'</div>'}
function show(){
 get('models').innerHTML=summary.filter(r=>r.case===get('scenario').value).map(r=>{
 const label={joint:'مدل ترکیبی',adjusted:'مدل اصلاح‌شده',agreement:'شرط توافق'}[r.method];
 return '<div class="row"><div class="labels"><strong>'+label+'</strong><b>درست '+fmt(r.correct)+'</b><em>خطا '+fmt(r.wrong)+'</em><span>بی‌تصمیم '+fmt(r.abstain)+'</span></div>'+bar([r.correct,r.wrong,r.abstain])+'</div>'}).join('');
 get('power').innerHTML=precision.filter(r=>r.n===get('count').value&&r.effect===get('effect').value).map(r=>{
 const label=r.allocation==='balanced'?'متعادل':'متمرکز';
 return '<div class="row"><div class="labels"><strong>'+label+'</strong><b>'+(r.effect==='0'?'مثبت کاذب ':'توان ')+fmt(r.reject)+'</b><span>پوشش بازه اطمینان '+fmt(r.coverage)+'</span></div>'+bar([r.reject])+'</div>'}).join('');
}
document.querySelectorAll('select').forEach(x=>x.onchange=show);show()
</script></html>"""
page=page.replace('FONTS',fonts).replace('SUMMARY',json.dumps(table('summary'))).replace('PRECISION',json.dumps(table('precision')))
assert page.count('@font-face')==2 and not set('ۀةٔ').intersection(page)
(p/'results.fa.html').write_bytes(page.encode())
