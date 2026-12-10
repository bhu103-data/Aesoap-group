import functools, http.server, threading, json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
site=Path('site').resolve()
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*args,**kw): super().__init__(*args,directory=str(site),**kw)
 def log_message(self,*args): pass
 def send_head(self):
  # Chromium seeks within MP4 using HTTP byte ranges. SimpleHTTPRequestHandler
  # ignores Range; implement single ranges for local static QA, not production.
  self._remaining=None
  path=Path(self.translate_path(self.path))
  header=self.headers.get('Range')
  if not header or not path.is_file():
   return super().send_head()
  import re
  size=path.stat().st_size
  match=re.fullmatch(r'bytes=(\d*)-(\d*)',header)
  if not match or not size or not any(match.groups()):
   self.send_response(416);self.send_header('Content-Range',f'bytes */{size}');self.end_headers();return None
  first,last=match.groups()
  if first:
   start=int(first);end=min(int(last),size-1) if last else size-1
  else:
   start=max(0,size-int(last));end=size-1
  if start>=size or end<start:
   self.send_response(416);self.send_header('Content-Range',f'bytes */{size}');self.end_headers();return None
  f=path.open('rb');f.seek(start);self._remaining=end-start+1
  self.send_response(206)
  self.send_header('Content-Type',self.guess_type(str(path)))
  self.send_header('Accept-Ranges','bytes')
  self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
  self.send_header('Content-Length',str(self._remaining))
  self.end_headers();return f
 def copyfile(self,source,output):
  try:
   if self._remaining is None:return super().copyfile(source,output)
   while self._remaining:
    chunk=source.read(min(self._remaining,65536))
    if not chunk:break
    output.write(chunk);self._remaining-=len(chunk)
  except (BrokenPipeError,ConnectionResetError):
   # Media clients legitimately abort a request after receiving enough bytes.
   pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
out=[]
try:
 with sync_playwright() as pw:
  # The hosted runner includes Google Chrome with proprietary H.264/AAC support.
  # Playwright's bundled Chromium may lack these codecs. Never transcode or skip
  # the film merely to satisfy a test browser.
  browser=pw.chromium.launch(channel='chrome')
  for w,h in [(1440,900),(768,1024),(390,844)]:
   page=browser.new_page(viewport={'width':w,'height':h})
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(base+'?release=281-r6#intro',wait_until='load')
   page.wait_for_selector('#art-catalogue .ac-photo-shadow',state='attached')
   page.wait_for_timeout(1500)
   page.wait_for_function("()=>{const i=document.querySelector('.r7-frame .ac-concept-scene');return i&&i.complete&&i.naturalWidth>=1600&&i.naturalHeight>=900}")
   hero=page.locator('#art-catalogue .ac-hero')
   hero.scroll_into_view_if_needed()
   assert hero.locator('h1').first.inner_text()=='A Library for Women'
   assert hero.locator('.ac-cta').first.is_visible()
   assert hero.locator('.r7-optics').count()==1
   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')
   data=page.evaluate("""()=>{const r=document.getElementById('art-catalogue'),i=r.querySelector('.ac-concept-scene');return {title:r.querySelector('#ac-library h2').textContent,products:r.querySelectorAll('.ac-exhibition .ac-product').length,duplicates:document.querySelectorAll('#compare .vd-products').length,canvas:r.querySelectorAll('.ac-relight-canvas').length,photo:i.naturalWidth>0&&getComputedStyle(i).visibility==='visible',overflow:document.documentElement.scrollWidth>innerWidth+2,broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.src&&i.getBoundingClientRect().width>0).length,templates:document.querySelectorAll('template[id^=wl-original]').length}}""")
   assert data['title']=='A Library for Women' and data['products']==5 and data['duplicates']==0 and data['canvas']==0 and data['photo'] and not data['overflow'] and not data['broken'] and data['templates']==11,data
   page.locator('#ac-compare button[data-ac-mode=unit]').click()
   assert page.locator('#ac-compare .ac-price').first.inner_text()=='$0.58'
   page.locator('#ac-compare button[data-ac-mode=shelf]').click()
   page.screenshot(path=f'qa-r6-{w}-before-film.png')
   # Inventory every rendered, named chapter at each viewport, not just the hero.
   chapters=page.evaluate("""()=>Array.from(document.querySelectorAll('main section[id], #web-story section[id], #art-catalogue section[id]')).filter(e=>e.getBoundingClientRect().height>0&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none').map(e=>({id:e.id,title:e.querySelector('h1,h2,h3')?.textContent?.trim()||'',width:Math.round(e.getBoundingClientRect().width),height:Math.round(e.getBoundingClientRect().height)}))""")
   for n,chapter in enumerate(chapters):
    page.evaluate("(id)=>document.getElementById(id).scrollIntoView({block:'start',behavior:'instant'})",chapter['id'])
    page.wait_for_timeout(200)
    page.screenshot(path=f'qa-r6-{w}-section-{n:02d}.png')
   data['chapters']=chapters
   print('Chapter inventory:',w,json.dumps(chapters),flush=True)
   page.locator('#parody').scroll_into_view_if_needed()
   v=page.locator('#parody .vd-film video').first
   assert v.evaluate("(v)=>!!v.canPlayType('video/mp4; codecs=avc1.640028')"),'QA browser lacks required H.264 support'
   v.evaluate("(v)=>{v.preload='metadata';if(v.readyState===0)v.load()}")
   try:
    page.wait_for_function("()=>{const v=document.querySelector('#parody .vd-film video');return v&&Number.isFinite(v.duration)&&v.readyState>=1}",timeout=30000)
   except Exception:
    print('Media diagnostics:',v.evaluate("(v)=>({src:v.currentSrc,networkState:v.networkState,readyState:v.readyState,error:v.error&&{code:v.error.code,message:v.error.message},h264:v.canPlayType('video/mp4; codecs=avc1.640028')})"),flush=True)
    raise
   assert abs(v.evaluate('(v)=>v.duration')-48.55)<.1
   assert v.evaluate("(v)=>v.videoWidth===1920&&v.videoHeight===1080")
   page.wait_for_function("()=>document.querySelector('#parody .vd-film video track[src$=\"price-paradox-v281.vtt\"]')!==null")
   track=v.locator('track[src$="price-paradox-v281.vtt"]').first
   prior=track.evaluate("(t)=>{const old=t.track.mode;t.track.mode='hidden';return old}")
   page.wait_for_function("()=>{const t=document.querySelector('#parody .vd-film video track[src$=\"price-paradox-v281.vtt\"]');return t&&t.readyState===2&&t.track.cues&&t.track.cues.length===28}",timeout=15000)
   track.evaluate("(t,old)=>t.track.mode=old",prior)
   data['native_caption_count']=28
   # Decode and play real frames, rather than treating metadata alone as success.
   v.evaluate("(v)=>{v.muted=true;return v.play()}")
   page.wait_for_function("()=>{const v=document.querySelector('#parody .vd-film video');return v.currentTime>.5&&!v.paused}",timeout=15000)
   v.evaluate("(v)=>v.pause()")
   page.evaluate("window.scrollTo(0,0)")
   page.wait_for_timeout(300)
   page.screenshot(path=f'qa-r6-{w}.png')
   page.emulate_media(reduced_motion='reduce')
   page.wait_for_timeout(200)
   assert page.locator('.ac-photo-shadow').evaluate("(e)=>getComputedStyle(e).display==='none'")
   assert hero.locator('.r7-optics').evaluate("(e)=>getComputedStyle(e).display==='none'")
   assert not errors,errors
   out.append({'width':w,**data,'movie_duration':48.55,'errors':errors})
   page.close()
  browser.close()
  # R16: independent WebKit engine regression, not a physical iOS device test.
  # Chrome retains the full original film/caption gate above.
  if __import__('os').environ.get('AESOAP_WEBKIT_QA')=='1':
   wk=pw.webkit.launch()
   revision=json.loads((site/'release.json').read_text())['entry_revision']
   for w,h in [(1440,900),(768,1024),(390,844),(414,896)]:
    options={'viewport':{'width':w,'height':h}}
    if w<=414:
     options.update(is_mobile=True,has_touch=True,device_scale_factor=3)
    ctx=wk.new_context(**options)
    page=ctx.new_page()
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(base+'?release=281-r1&utm_source=webkit#intro',wait_until='load')
    page.wait_for_function("(rev)=>location.hash==='#ac-home'&&new URLSearchParams(location.search).get('release')===rev",arg=revision)
    assert page.evaluate("()=>new URLSearchParams(location.search).get('utm_source')")=='webkit'
    assert page.locator('meta[name=aesoap-home-revision]').get_attribute('content')==revision
    hero=page.locator('#art-catalogue .ac-hero')
    hero.scroll_into_view_if_needed()
    page.wait_for_function("()=>document.querySelector('.r7-frame .ac-concept-scene')?.naturalWidth>=1600")
    assert not hero.locator('.r11-landscape').is_visible()
    assert hero.locator('#r9-insect').count()==1
    assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2")
    assert hero.locator('.r8-motion-toggle').count()==0
    assert hero.locator('.r22-page').count()==1
    page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
    assert hero.locator('.r22-page').evaluate("(e)=>getComputedStyle(e).animationPlayState")=='running'
    page.screenshot(path=f'qa-r6-webkit-{w}-hero.png')
    study=page.locator('.r20-reading-study')
    study.scroll_into_view_if_needed()
    page.wait_for_function("()=>document.querySelector('.r20-reading-study').classList.contains('r20-reading-active')")
    assert study.locator('.r22-page').count()==1
    # WebKit may deliver the intersection class change before the SVG
    # animation style has been recalculated. Await BOTH actual states,
    # then verify time advances; do not bypass a genuine animation defect.
    try:
     page.wait_for_function("""()=>{const lib=document.querySelector('.r20-reading-study .r22-page'),home=document.querySelector('#art-catalogue .ac-hero .r22-page');return lib&&home&&getComputedStyle(lib).animationPlayState==='running'&&getComputedStyle(home).animationPlayState==='paused'}""",timeout=10000)
    except Exception:
     print('WebKit reader lifecycle diagnostic:',page.evaluate("""()=>{const lib=document.querySelector('.r20-reading-study'),home=document.querySelector('#art-catalogue .ac-hero');return {hidden:document.hidden,pageActive:document.documentElement.dataset.aesoapPageActive,reduced:matchMedia('(prefers-reduced-motion:reduce)').matches,libraryActive:lib.className,homeActive:home.dataset.r7Active,libraryRect:lib.getBoundingClientRect().toJSON(),animations:[lib,home].map(n=>{const e=n.querySelector('.r22-page');const c=getComputedStyle(e);return {name:c.animationName,state:c.animationPlayState,animations:e.getAnimations().map(a=>({state:a.playState,time:a.currentTime}))}})}}"""),flush=True)
     raise
    clock=study.locator('.r22-page').evaluate("(e)=>e.getAnimations()[0]?.currentTime")
    assert clock is not None, 'Missing WebKit page animation clock'
    page.wait_for_function("(t)=>{const a=document.querySelector('.r20-reading-study .r22-page').getAnimations()[0];return a&&a.playState==='running'&&a.currentTime>t+50}",arg=clock,timeout=5000)
    assert hero.locator('.r22-page').evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
    page.screenshot(path=f'qa-r6-webkit-{w}-reading.png')
    for cid,count in [('wl-4',3),('wl-5',2),('wl-7',3)]:
     gallery=page.locator('#'+cid+' .r21-panel-gallery')
     gallery.scroll_into_view_if_needed()
     assert gallery.locator('.r21-panel').count()==count,cid
     assert gallery.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2'),cid
     page.screenshot(path=f'qa-r6-webkit-{w}-{cid}-panels.png')
    hero.scroll_into_view_if_needed()
    page.locator('.r12-detail-trigger').click()
    dialog=page.locator('#r12-product-dialog')
    assert dialog.is_visible()
    dialog.locator('img').evaluate('(i)=>i.decode()')
    assert dialog.locator('img').evaluate('(i)=>i.naturalWidth>0')
    assert dialog.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2')
    page.screenshot(path=f'qa-r6-webkit-{w}-product.png')
    dialog.locator('.r12-close').click()
    assert not dialog.is_visible()
    chapters=page.evaluate("""()=>[...new Set(document.querySelectorAll('main section[id],#web-story section[id],#art-catalogue section[id]'))].filter(e=>e.getBoundingClientRect().height>0&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none').map(e=>({id:e.id,title:e.querySelector('h1,h2,h3')?.textContent?.trim()||'',width:Math.round(e.getBoundingClientRect().width),height:Math.round(e.getBoundingClientRect().height)}))""")
    assert chapters
    for i,chapter in enumerate(chapters):
     page.evaluate("(id)=>document.getElementById(id).scrollIntoView({block:'start',behavior:'instant'})",chapter['id'])
     assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2"),chapter
     if w in (1440,390,414):
      page.screenshot(path=f'qa-r6-webkit-{w}-chapter-{i:02d}.png')
    v=page.locator('#parody .vd-film video').first
    media={'h264_supported':bool(v.evaluate("(v)=>v.canPlayType('video/mp4; codecs=avc1.640028')")),'playback_verified':False}
    if media['h264_supported']:
     v.evaluate("(v)=>{v.preload='metadata';if(v.readyState===0)v.load()}")
     page.wait_for_function("()=>{const v=document.querySelector('#parody .vd-film video');return v&&Number.isFinite(v.duration)&&v.readyState>=1}",timeout=30000)
     assert abs(v.evaluate('(v)=>v.duration')-48.55)<.1
     v.evaluate("(v)=>{v.muted=true;return v.play()}")
     page.wait_for_function("()=>{const v=document.querySelector('#parody .vd-film video');return v.currentTime>.5&&!v.paused}",timeout=15000)
     v.evaluate("(v)=>v.pause()")
     media['playback_verified']=True
    else:
     media['limitation']='Linux WebKit build lacks H.264; physical iOS Safari playback remains unverified.'
    page.emulate_media(reduced_motion='reduce')
    assert hero.locator('.r8-scene').evaluate("(e)=>getComputedStyle(e).display==='none'")
    assert not hero.locator('.r11-landscape').is_visible()
    assert hero.locator('.r22-page').evaluate("(e)=>getComputedStyle(e).animationName")=='none'
    assert errors == [],errors
    out.append({'engine':'webkit-linux','width':w,'height':h,'revision':revision,'chapters':chapters,'media':media,'errors':errors,'physical_ios_verified':False})
    ctx.close()
   wk.close()
finally:server.shutdown()
print(json.dumps(out,indent=2))
Path('qa-r6.json').write_text(json.dumps(out,indent=2))
