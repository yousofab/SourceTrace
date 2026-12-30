"""Optional UI acceptance. No external service, human input or persisted responses."""
from pathlib import Path
import tempfile,os,json
from playwright.sync_api import sync_playwright
from copy import deepcopy

def test():
    from review import read,review
    with sync_playwright() as pw,tempfile.TemporaryDirectory() as tmp:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
        page=b.new_page(accept_downloads=True)
        errors=[];network=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('request',lambda r:network.append(r.url) if r.url.startswith('http') else None)
        for lang,width in [('fa',375),('en',1280)]:
            page.set_viewport_size(dict(width=width,height=800))
            for i,mode in enumerate(('balanced','focused','words')):
                page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
                if lang=='en':page.get_by_text('English',exact=True).click()
                page.locator('.paths button').nth(i).click()
                page.locator('#panel button').first.click()
                page.evaluate("""async () => {
                  const wait=()=>new Promise(ok=>requestAnimationFrame(ok));
                  for(let j=0;j<800;j++){
                    await wait();
                    if(document.body.scrollWidth>innerWidth)throw Error('overflow');
                    if(document.querySelector('#status').textContent.includes('LOCAL'))return;
                    const opts=document.querySelectorAll('.actions button');
                    const next=opts.length?opts[rows.length%4]:document.querySelector('#panel button');
                    if(!next.disabled)next.click()
                  }throw Error('incomplete')
                }""")
                dest=Path(tmp)/'dummy.st19.json'
                with page.expect_download() as save:
                    page.locator('#panel button').first.click()
                save.value.save_as(dest)
                data=json.loads(dest.read_text())
                assert data['lang']==lang and data['mode']==mode
                out=read(data)
                info=review(tmp)[lang+'-'+mode]
                assert info['files']==1
                twin=Path(tmp)/'duplicate.st19.json'
                twin.write_bytes(dest.read_bytes())
                try:review(tmp)
                except ValueError:pass
                else:raise AssertionError('duplicate')
                twin.unlink()
                for key in ('id','ms','event','mode','answer','pos','hidden','order'):
                    d=deepcopy(data)
                    if key=='id':d['rows'][0]['id']=d['rows'][1]['id']
                    if key=='ms':d['rows'][0]['ms']+=40
                    if key=='event':d['events'][0][1]=99
                    if key=='mode':d['mode']='x'
                    if key=='answer':d['rows'][0]['answer']=9
                    if key=='pos':d['rows'][0]['pos']=False
                    if key=='hidden':d['rows'][0]['hidden']=not d['rows'][0]['hidden']
                    if key=='order':d['rows'].reverse()
                    try:read(d)
                    except ValueError:pass
                    else:raise AssertionError(key)
                print(lang,mode,len(data['events']),len(data['rows']),flush=True)
                page.locator('#panel button').last.click()
                assert page.evaluate('rows.length+events.length+plan19.length')==0
        page.goto(Path(__file__).with_name('results.fa.html').resolve().as_uri())
        for w in [360,1280]:
            page.set_viewport_size(dict(width=w,height=760))
            for selector in ('scenario','count','effect'):
                control=page.locator('#'+selector)
                for i in range(control.locator('option').count()):
                    control.select_option(index=i)
                    assert page.locator('.track').count()==5
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors and not network,(errors,network)
        b.close()

if __name__=='__main__':test()
