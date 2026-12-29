"""Integration with real Chromium. Only machine-generated records."""
import tempfile,threading,os,json,sqlite3
from pathlib import Path
from playwright.sync_api import sync_playwright
from serve import make
from registry import ROOT,validate,analyze,register,mapping
with tempfile.TemporaryDirectory() as tmp,sync_playwright() as pw:
    path=Path(tmp)/'test.sqlite'
    server=make(0,path)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url='http://127.0.0.1:%s'%server.server_port
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for offline in (True,False):
        p=browser.new_page(viewport={'width':390,'height':844})
        p.set_default_timeout(4000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto((ROOT/'index.html').as_uri() if offline else url)
        if offline:
            p.evaluate("""window.showDirectoryPicker=async()=>({name:'mock',getFileHandle:async name=>({createWritable:async()=>({write:async data=>localStorage.setItem(name,data),close:async()=>{}})})})""")
            p.get_by_text('انتخاب پوشه ذخیره خودکار').click()
        else:p.get_by_text('English').click()
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert p.evaluate("Array.from(document.fonts).length===2")
        assert p.evaluate("""()=>Array.from({length:64},(_,v)=>plan(v).map(x=>[x.id,x.t,x.I,x.E,x.J]))""")==[[[i,*x] for i,x in mapping(v).items()] for v in range(64)]
        p.locator('#box button.go').click()
        p.evaluate("()=>{for(let k=0;k<48;k++)document.querySelector('#box .go').click()}")
        for t in range(4):
            if t==1 and not offline:
                with p.expect_download() as dl:p.locator('#box button.go').click()
                dest=Path(tmp)/'resume.json'
                dl.value.save_as(dest)
                p.reload()
                p.locator('input[type=file]').last.set_input_files(dest)
                p.wait_for_function("s?.stage==='wait'")
            p.locator('#box button').last.click()
            p.evaluate("""()=>{for(let k=0;k<12;k++){
             document.querySelectorAll('#box button')[k%4].click()
             if(k%4<2)document.querySelectorAll('#box button')[k%4].click()
            }}""")
        assert not errors,errors
        d=p.evaluate('result()')
        validate(d)
        assert all(r[3]==[1,2,None,None][i%4] for i,r in enumerate(d['rows']))
        assert len(analyze(d)['conditional_switch'])==47
        if offline:
            p.evaluate('pending')
            assert json.loads(p.evaluate("localStorage.getItem(s.code+'.result.json')"))==d
            assert not path.exists()
        else:
            assert not path.exists()
            p.get_by_text('Save to local registry').click()
            p.get_by_text('Saved',exact=True).wait_for()
            assert not register(d,path)
            d['rows'][0][2]+=1
            try:register(d,path)
            except ValueError:pass
            else:raise AssertionError('conflict')
            for origin,status in [('https://invalid.example',403),(url,400)]:
                assert p.request.post(url+'results',headers={'Origin':origin},data={'bad':True}).status==status
            assert p.request.get(url+'private/registry.sqlite').status==404
        p.close()
    browser.close()
    server.shutdown()
print('Chromium: 64 lists, FA/EN, offline mock directory, resume, scores, local submit, privacy checks passed')
