"""Run the same built website on macOS WebKit and Windows Chrome.
Not a claim of physical devices or native Safari.app testing."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import json, hashlib, platform
from playwright.sync_api import sync_playwright

site=Path('site').resolve()
manifest=json.loads((site/'release.json').read_text())
assert hashlib.sha256((site/'index.html').read_bytes()).hexdigest()==manifest['index_sha256']
assert platform.system() in ('Darwin','Windows')
is_mac=platform.system()=='Darwin'
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(site)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
out=Path('desktop-evidence');out.mkdir(exist_ok=True)
records=[]
try:
 with sync_playwright() as pw:
  browser=pw.webkit.launch() if is_mac else pw.chromium.launch(channel='chrome')
  for w,h in [(1280,720),(1440,900),(1728,1117)]:
   ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2)
   page=ctx.new_page();errors=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(url+'?release=281-r1&utm_source=macos#intro',wait_until='load')
   page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'",timeout=20000)
   assert page.evaluate('devicePixelRatio')==2
   assert page.locator('meta[name=aesoap-home-revision]').get_attribute('content')==manifest['entry_revision']
   assert page.evaluate("()=>location.hash==='#ac-home'&&new URLSearchParams(location.search).get('release')===document.querySelector('meta[name=aesoap-home-revision]').content")
   hero=page.locator('#art-catalogue .ac-hero')
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('.ac-hero').dataset.r7Active==='true'")
   assert hero.locator('.r8-motion-toggle').count()==0
   assert hero.locator('.ac-concept-scene').evaluate('(e)=>e.naturalWidth')>=1600
   geo=hero.evaluate("""e=>{const f=e.querySelector('.r7-frame').getBoundingClientRect(),c=e.querySelector('.ac-copy'),a=e.querySelector('.r8-actions').getBoundingClientRect(),t=c.querySelector('h1').getBoundingClientRect();return {readerX:f.left+f.width*600/1672,copyRight:Math.max(t.right,a.right),titleTop:t.top,actionsBottom:a.bottom,heroBottom:e.getBoundingClientRect().bottom}}""")
   assert geo['copyRight']<=geo['readerX']+8 and geo['actionsBottom']<=geo['heroBottom'],geo
   page.screenshot(path=str(out/f'{w}-retina-home.png'))
   # Scroll the artwork itself, not its caption; verify actual SVG animation time.
   study=page.locator('.r20-reading-study svg')
   study.evaluate("(e)=>e.scrollIntoView({block:'center',behavior:'instant'})")
   page.wait_for_function("""()=>{const p=document.querySelector('.r20-reading-study .r22-page'),h=document.querySelector('.ac-hero .r22-page');return p&&h&&getComputedStyle(p).animationPlayState==='running'&&getComputedStyle(h).animationPlayState==='paused'}""")
   t=study.locator('.r22-page').evaluate("(e)=>e.getAnimations()[0].currentTime")
   page.wait_for_function("(t)=>document.querySelector('.r20-reading-study .r22-page').getAnimations()[0].currentTime>t+50",arg=t)
   page.screenshot(path=str(out/f'{w}-retina-library.png'))
   for cid,n in [('wl-4',3),('wl-5',2),('wl-7',3)]:
    panel=page.locator('#'+cid+' .r21-panel-gallery')
    panel.scroll_into_view_if_needed()
    assert panel.locator('.r21-panel').count()==n
    assert panel.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2')
   assert page.evaluate("()=>document.getElementById('wl-2').nextElementSibling.id==='wl-1'")
   assert page.locator('template[id^=wl-original]').count()==11
   page.locator('.r22-global-tools .r22-bag').click()
   bag=page.locator('#r8-bag-dialog');assert bag.is_visible()
   bag.locator('.r8-close').click();assert not bag.is_visible()
   hero.scroll_into_view_if_needed();page.locator('.r12-detail-trigger').click()
   modal=page.locator('#r12-product-dialog');assert modal.is_visible()
   assert modal.evaluate('(e)=>{const r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth+1&&r.top>=0&&r.bottom<=innerHeight+1}')
   page.screenshot(path=str(out/f'{w}-retina-product.png'))
   modal.locator('.r12-close').click()
   v=page.locator('#parody .vd-film video').first
   v.scroll_into_view_if_needed()
   assert v.evaluate("(v)=>!!v.canPlayType('video/mp4; codecs=avc1.640028')")
   v.evaluate("(v)=>{v.muted=true;v.preload='metadata';if(v.readyState===0)v.load();return v.play()}")
   page.wait_for_function("()=>document.querySelector('#parody .vd-film video').currentTime>.5")
   assert abs(v.evaluate('(v)=>v.duration')-48.55)<.1
   v.evaluate('(v)=>v.pause()')
   page.screenshot(path=str(out/f'{w}-retina-film.png'))
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   assert not errors,errors
   page.emulate_media(reduced_motion='reduce')
   assert hero.locator('.r22-page').evaluate("(e)=>getComputedStyle(e).animationName")=='none'
   page.reload(wait_until='load')
   page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'")
   records.append({'width':w,'height':h,'dpr':2,'engine':'WebKit on macOS' if is_mac else 'Chrome on Windows','os':platform.platform(),'geometry':geo,'revision':manifest['entry_revision'],'film_played':True,'errors':errors})
   (out/'results.json').write_text(json.dumps(records,indent=2))
   ctx.close()
  browser.close()
finally:
 server.shutdown()
