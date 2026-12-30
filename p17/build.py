from pathlib import Path
p=Path(__file__).parent
frame=(p.parent/'p14/index.html').read_text().split('const $=id=>')[0]
core=(p.parent/'p14/core.js').read_text().split('function plan')[0]
assert 'connect-src \'none\'' in frame and frame.count('@font-face')==2
(p/'index.html').write_text(frame+core+(p/'task.js').read_text()+'</script></html>')
