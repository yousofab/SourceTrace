from registry import *
with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)
    f=folder/'session.json'
    subprocess.run(['node',str(ROOT/'check.cjs'),str(f)],check=True)
    subprocess.run(['node',str(ROOT/'server-test.cjs'),str(f)],check=True)
    assert sync([f,f],folder)==1
    assert sync([folder/'private.st14.json'],folder)==1
    d=json.loads(f.read_text())
    d['duration']+=1
    first={**d,'id':'00000000-0000-4000-8000-000000000001'}
    f.write_text(json.dumps({'format':'st14-backup','sessions':[first,d]}))
    try:sync([f],folder)
    except ValueError:pass
    else:raise AssertionError()
    assert sync([],folder)==1
for path in [ROOT/'index.html',ROOT/'dashboard.html',ROOT.parent/'docs/index.html',ROOT.parent/'p9/Reports.fa.html']:
    html=path.read_text(encoding='utf8')
    assert html.count('@font-face')==2 and all(c not in html for c in ['\u06c0','\u0629','\u0647\u0654'])
    if path.name!='Reports.fa.html':
        assert "connect-src 'none'" in html and 'fetch(' not in html
print('PASS: rollback, roundtrip, offline, fonts and Persian character checks')
