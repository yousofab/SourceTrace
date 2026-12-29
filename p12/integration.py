import urllib.request as req, urllib.error as err
import tempfile,threading,subprocess,json
from registry import ROOT,register,analyze
from serve import make
from pathlib import Path
req.install_opener(req.build_opener(req.ProxyHandler({})))
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'registry.sqlite'
    f=Path(tmp)/'example.result.json'
    subprocess.run(['node',str(ROOT/'test.cjs'),str(f)],check=True)
    d=json.loads(f.read_text())
    assert len(analyze(d)['conditional_switch'])==47
    httpd=make(0,path)
    threading.Thread(target=httpd.serve_forever,daemon=True).start()
    url='http://127.0.0.1:%s'%httpd.server_port
    assert b'const registry=true' in req.urlopen(url).read()
    assert not path.exists()
    def post(data,origin=url):
        try:return req.urlopen(req.Request(url+'/results',json.dumps(data).encode(),{'Origin':origin,'Content-Type':'application/json'})).status
        except err.HTTPError as e:return e.code
    assert post(d,'https://invalid.example')==403
    assert post({"bad":True})==400
    assert post(d)==201 and post(d)==200
    d['rows'][0][2]+=1
    assert post(d)==400
    try:req.urlopen(url+'/private/registry.sqlite')
    except err.HTTPError as e:assert e.code==404
    else:raise AssertionError()
    httpd.shutdown()
    httpd.server_close()
print('HTTP, SQLite, validation, duplicate handling, scoring passed')
from summary import aggregate
try:aggregate([d]*19)
except ValueError:pass
else:raise AssertionError()
assert aggregate([d]*20+[{**d,'demo':True}])['binary']==480
