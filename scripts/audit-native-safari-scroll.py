"""Actual Safari app A/B scroll lab on hosted macOS, not physical trackpad FPS."""
import hashlib,json,time,platform
from pathlib import Path
from urllib.request import Request,urlopen
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import WebDriverException
BASE='https://bhu103-data.github.io/Aesoap-group/'
OUT=Path('native-safari-scroll-evidence');OUT.mkdir(exist_ok=True)
def get(path):
    with urlopen(Request(BASE+path,headers={'Cache-Control':'no-cache','Accept-Encoding':'identity'}),timeout=30) as r:return r.read()
manifest=json.loads(get('release.json?native='+str(time.time_ns())))
expected=manifest['index_sha256']
assert hashlib.sha256(get('')).hexdigest()==expected
patch=Path('styles/scroll-input-lab-candidate.html').read_text()
# Capture frame intervals without forcing layout on every animation frame.
START="""const x={frames:[],last:null,active:true,start:scrollY,events:0};window.__nativeScrollLab=x;
x.listener=()=>x.events++;addEventListener('scroll',x.listener,{passive:true});
function tick(t){if(!x.active)return;if(x.last!==null)x.frames.push(t-x.last);x.last=t;requestAnimationFrame(tick)}requestAnimationFrame(tick);"""
STOP="""const x=window.__nativeScrollLab;x.active=false;removeEventListener('scroll',x.listener);const h=document.querySelector('body>header').getBoundingClientRect();return {frames:x.frames,distance:scrollY-x.start,events:x.events,header:[h.top,h.height],overflow:document.documentElement.scrollWidth>innerWidth+2};"""
JS_SCROLL="""const done=arguments[arguments.length-1],origin=scrollY;let start;function step(t){if(start===undefined)start=t;scrollTo({top:origin+624*Math.min(1,(t-start)/900),behavior:'instant'});if(t-start<900)requestAnimationFrame(step);else done()}requestAnimationFrame(step);"""
def stats(samples):
    s=sorted(samples)
    return {'samples':len(s),'p50_ms':round(s[int((len(s)-1)*.5)],2) if s else None,'p95_ms':round(s[int((len(s)-1)*.95)],2) if s else None,'over_50ms':sum(v>50 for v in s)}
results=[];failures=[]
assert platform.system()=='Darwin'
d=webdriver.Safari()
try:
    d.set_page_load_timeout(60);d.set_script_timeout(30)
    for width,height in [(1440,900),(1024,768)]:
        d.set_window_size(width,height)
        for variant in ['baseline','candidate']:
            # Unique URL forces a fresh document rather than a hash-only navigation.
            d.get(BASE+'?native_lab='+str(time.time_ns()))
            WebDriverWait(d,40).until(lambda b:b.execute_script("return document.documentElement.dataset.aesoapBoot==='ready'"))
            assert hashlib.sha256(get('')).hexdigest()==expected,'Published release drift'
            if variant=='candidate':
                d.execute_script("""const box=document.createElement('template');box.innerHTML=arguments[0];for(const item of box.content.children){const node=document.createElement(item.tagName);node.id=item.id;node.textContent=item.textContent;document.body.append(node)}""",patch)
                assert d.execute_script("return !!document.getElementById('scroll-input-lab-candidate-js')")
            for section in ['ac-home','site-opening','intro','ac-library','wl-4','wl-7']:
                d.execute_script("document.getElementById(arguments[0]).scrollIntoView({block:'start',behavior:'instant'})",section)
                time.sleep(.5)
                d.execute_script(START)
                mode='webdriver-wheel'
                try:
                    ActionChains(d).scroll_by_amount(0,624).perform()
                    time.sleep(.9)
                    if abs(d.execute_script("return scrollY-window.__nativeScrollLab.start"))<30:
                        raise WebDriverException('Wheel did not move document')
                except WebDriverException:
                    # Distinguish fallback; never call JS scrolling native input.
                    d.execute_script(STOP)
                    d.execute_script("document.getElementById(arguments[0]).scrollIntoView({block:'start',behavior:'instant'})",section)
                    time.sleep(.5);d.execute_script(START)
                    mode='programmatic-scroll-no-native-wheel'
                    d.execute_async_script(JS_SCROLL)
                time.sleep(.3)
                r=d.execute_script(STOP);r.update(stats(r.pop('frames')))
                r.update(variant=variant,requested_width=width,section=section,input=mode,viewport=d.execute_script("return [innerWidth,innerHeight,devicePixelRatio]"))
                results.append(r)
                if r['events']<1 or abs(r['distance'])<30 or r['overflow'] or abs(r['header'][0])>3 or not 44<=r['header'][1]<=77:failures.append(r)
                if variant=='candidate':
                    WebDriverWait(d,5).until(lambda b:b.execute_script("return document.documentElement.dataset.aesoapInputScroll!=='true'"))
                    assert d.execute_script("const i=document.querySelector('.r7-frame .ac-concept-scene');return i&&i.naturalWidth>0&&getComputedStyle(i).visibility==='visible'")
                    if r['p95_ms'] is None or r['p95_ms']>50:failures.append(r)
                if section in ('ac-home','wl-4'):
                    d.save_screenshot(str(OUT/f'{width}-{variant}-{section}.png'))
                print(json.dumps(r),flush=True)
    assert json.loads(get('release.json?native='+str(time.time_ns())))['index_sha256']==expected,'Published release changed during comparison'
finally:
    (OUT/'results.json').write_text(json.dumps({'browser':d.capabilities,'os':platform.platform(),'architecture':platform.machine(),'index_sha256':expected,'physical_user_mac':False,'results':results,'failures':failures},indent=2))
    d.quit()
assert not failures,'Native Safari candidate exceeded existing gate; see evidence'
