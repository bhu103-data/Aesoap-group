"""Native desktop Safari verification on real macOS runners.
WebKit emulation, HTTP user agent and screenshots alone are not sufficient.
Fail on deployment drift; retain partial evidence on failures.
"""
import hashlib,json,os,platform,time
from pathlib import Path
from urllib.request import Request,urlopen
from selenium import webdriver
from selenium.webdriver.safari.service import Service
from selenium.webdriver.support.ui import WebDriverWait
BASE='https://bhu103-data.github.io/Aesoap-group/'
out=Path('native-mac-evidence');out.mkdir(exist_ok=True)
assert platform.system()=='Darwin'
def manifest():
    with urlopen(Request(BASE+'release.json?native='+str(time.time_ns()),headers={'Cache-Control':'no-cache'}),timeout=30) as r:
        return json.load(r)
m=manifest()
expected=os.environ['EXPECTED_INDEX_SHA']
assert m['index_sha256']==expected,('release drift at start',m['index_sha256'],expected)
(out/'manifest.json').write_text(json.dumps(m,indent=2))
d=webdriver.Safari(service=Service(executable_path='/usr/bin/safaridriver'))
d.set_page_load_timeout(60)
d.set_script_timeout(45)
wait=WebDriverWait(d,30)
results=[]
def js(code,*args):return d.execute_script(code,*args)
def snap(name):d.save_screenshot(str(out/(name+'.png')))
try:
    assert d.capabilities.get('browserName','').lower()=='safari',d.capabilities
    for width,height in [(1440,900),(1280,800),(1024,768)]:
        d.set_window_size(width,height)
        for state,url in [('fresh',BASE),('refresh',None),('legacy',BASE+'?release=281-r1&utm_source=native-mac#intro')]:
            if url:d.get(url)
            else:d.refresh()
            wait.until(lambda _:js("return !!document.querySelector('.r7-frame .ac-concept-scene')?.naturalWidth && document.querySelectorAll('.r22-global-tools .r22-control').length===3"))
            actual=d.execute_async_script("""const done=arguments[arguments.length-1];fetch(location.href,{cache:'no-store'}).then(r=>r.arrayBuffer()).then(b=>crypto.subtle.digest('SHA-256',b)).then(b=>done([...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join(''))).catch(e=>done(String(e)))""")
            assert actual==expected,(width,state,'Safari fetched a different document',actual,expected)
            assert js("return document.querySelector('meta[name=aesoap-home-revision]').content")==m['entry_revision']
            if state=='legacy':
                wait.until(lambda _:js("return location.hash==='#ac-home'&&new URLSearchParams(location.search).get('release')===arguments[0]",m['entry_revision']))
            assert js("return document.querySelectorAll('template[id^=wl-original]').length===11")
            assert js("return document.documentElement.scrollWidth<=innerWidth+2")
            assert js("return document.querySelectorAll('#parody .vd-film video').length>=1")
            snap(f'{width}-{state}-home')
            for cid in ['ac-home','intro','ac-library','wl-4','wl-7']:
                js("document.getElementById(arguments[0]).scrollIntoView({block:'start',behavior:'instant'})",cid)
                wait.until(lambda _:js("return document.documentElement.dataset.aesoapScrolling!=='true'"))
                geometry=js("""const h=document.querySelector('body>header'),r=h.getBoundingClientRect(),section=document.getElementById(arguments[0]);return {viewport:[innerWidth,innerHeight],dpr:devicePixelRatio,header:[r.left,r.top,r.right,r.bottom,r.height],background:getComputedStyle(h).backgroundColor,single:h.dataset.r38SingleRow,overflow:document.documentElement.scrollWidth>innerWidth+2,images:[...section.querySelectorAll('img')].filter(i=>i.getClientRects().length&&i.clientWidth>0&&i.clientHeight>0&&getComputedStyle(i).visibility!=='hidden').map(i=>{i.loading='eager';return {src:i.currentSrc||i.src,fit:getComputedStyle(i).objectFit}})}}""",cid)
                assert not geometry['overflow'] and geometry['header'][0]>=-1 and geometry['header'][2]<=geometry['viewport'][0]+1,(width,state,cid,geometry)
                assert 44<=geometry['header'][4]<=77 and geometry['single']=='true',(width,state,cid,geometry)
                assert geometry['background']=='rgb(250, 249, 246)',geometry
                if cid in ['wl-4','wl-7']:
                    images=d.execute_async_script("""const cid=arguments[0],done=arguments[arguments.length-1];const ims=[...document.querySelectorAll('#'+cid+' .r21-panel-gallery .r21-panel img')];Promise.all(ims.map(async i=>{i.loading='eager';await i.decode();const r=i.getBoundingClientRect();return {source:i.currentSrc||i.src,native:[i.naturalWidth,i.naturalHeight],box:[r.width,r.height],fit:getComputedStyle(i).objectFit}})).then(done).catch(e=>done({error:String(e)}))""",cid)
                    assert isinstance(images,list) and len(images)==3,(width,state,cid,images)
                    for i in images:
                        assert min(i['native'])>0 and min(i['box'])>0 and i['fit']=='contain',(cid,i)
                        assert abs((i['box'][0]/i['box'][1])/(i['native'][0]/i['native'][1])-1)<.035,(cid,i)
                    geometry['campaign_images']=images
                results.append({'width_requested':width,'state':state,'chapter':cid,'geometry':geometry})
                (out/'results.json').write_text(json.dumps(results,indent=2))
                if state=='fresh':snap(f'{width}-{cid}')
            js("window.scrollTo({top:0,behavior:'instant'})")
            from selenium.webdriver.common.by import By
            d.find_element(By.CSS_SELECTOR,'.r22-global-tools .r22-bag').click()
            wait.until(lambda _:js("return document.querySelector('#r8-bag-dialog').open"))
            d.find_element(By.CSS_SELECTOR,'#r8-bag-dialog .r8-close').click()
            wait.until(lambda _:js("return !document.querySelector('#r8-bag-dialog').open"))
    assert manifest()['index_sha256']==expected,'Deployment changed during native Safari QA'
    (out/'native-safari-success.json').write_text(json.dumps({'index_sha256':expected,'os':platform.platform(),'arch':platform.machine(),'capabilities':d.capabilities,'native_safari_app':True,'physical_mac':False,'chapter_visits':len(results)},indent=2))
finally:
    d.quit()
