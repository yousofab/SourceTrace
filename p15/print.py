from pathlib import Path
import re,subprocess
root=Path(__file__).parent
font=''.join(re.findall(r'@font-face[^}]+}',(root.parent/'p14/index.html').read_text('utf8')))
assert font.count('@font-face')==2
s=(root/'sheets.md').read_text().split('## English')
out=['''<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SourceTrace 15 | Draft</title><style>''',font,'''
body{margin:auto;max-width:780px;padding:24px;color:#14353f;font:22px/1.65 'B Nazanin',serif}header,h1{color:#006960}header{font:bold 15px Arial;border-bottom:2px solid;padding:10px 0}article{padding:1em 0}article[lang=en]{font:18px/1.6 Georgia,serif}h1{font-size:1.55em} @media print{body{padding:0;font-size:17pt}article+article{break-before:page}article[lang=en]{font-size:13pt}@page{size:A4;margin:18mm}}</style>''']
for lang,direction,md in [('fa','rtl',s[0]),('en','ltr','# Draft only'+s[1])]:
    out.append(f'<article lang="{lang}" dir="{direction}"><header dir="ltr">SourceTrace  /  15     ·     REVIEW ONLY</header>')
    out.append(subprocess.check_output(['pandoc','-f','gfm','-t','html'],input=md.encode()).decode()+'</article>')
(root/'sheets.html').write_text(''.join(out)+'</html>',encoding='utf8')
