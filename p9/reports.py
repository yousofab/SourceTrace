"""Render Markdown archive using local pandoc. Fonts come from the offline runner."""
from pathlib import Path
import re,subprocess
root=Path(__file__).parent
source=(root/'index.html').read_text(encoding='utf8')
fonts='\n'.join(re.findall(r'@font-face[^}]+}',source))
base=root.parent
paths=[base/'REPORT.fa.md',base/'PHASE2.fa.md']+[base/f'p{i}/REPORT.fa.md' for i in range(3,11)]
out=['''<!doctype html><html dir="rtl" lang="fa"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SourceTrace | گزارش پژوهش</title><style>''',fonts,'''
*{box-sizing:border-box}body{max-width:900px;margin:auto;padding:24px;color:#183541;font:23px/1.76 'B Nazanin',serif}h1,h2,h3,b,strong{font-weight:700;line-height:1.55}h1{font-size:1.6em}h2{font-size:1.25em;color:#006b64}a{color:#006b64}nav{display:flex;flex-wrap:wrap;gap:12px}nav a{padding:0 12px;border:1px solid #adccc6;border-radius:8px;text-decoration:none}table{border-collapse:collapse;width:100%;font-size:.92em}td,th{padding:5px;border-bottom:1px solid #cdd}th{background:#e5f6ef}pre{direction:ltr;text-align:left;background:#f0f6f7;padding:15px;overflow:auto}code{font:15px monospace}article{border-top:3px solid #08786d;margin-top:24px;overflow-x:auto}p{overflow-wrap:anywhere} @media print{article{break-before:page;overflow:visible}nav{display:none}h1,h2{break-after:avoid}tr{break-inside:avoid}body{font-size:16pt}}
</style><header><b dir="ltr">SourceTrace</b> | گزارش‌های پژوهش</header><nav>''']
for i in range(10,0,-1):
    out.append(f'<a href="#p{i}">مرحله {str(i).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))}</a>')
out.append('</nav>')
for i in range(10,0,-1):
    src=paths[i-1]
    html=subprocess.check_output(['pandoc','-f','gfm','-t','html','--id-prefix',f's{i}-',str(src)]).decode()
    url='https://github.com/yousofab/SourceTrace/blob/main/'+('' if i<=2 else f'p{i}/')
    html=re.sub('href="(?!https?://|#|mailto:)',lambda m:'href="'+url,html)
    out.append(f'<article id="p{i}">'+html+'</article>')
(root/'Reports.fa.html').write_text(''.join(out)+'</html>',encoding='utf8')
