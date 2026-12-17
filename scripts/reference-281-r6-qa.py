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
   # Match displayed prices to products rather than the editorial order.
   def price_table():
    return dict(page.locator('#ac-compare .ac-product').evaluate_all(
      "(cards)=>cards.map(card=>[card.querySelector('.ac-plinth strong').textContent.trim(),card.querySelector('.ac-price').textContent.trim()])"))
   page.locator('#ac-compare button[data-ac-mode=unit]').click()
   assert price_table()=={"Aesop":"$9.80","Softsoap":"$0.58","Dial":"$0.77","Method":"$1.32","Mrs. Meyer's":"$1.43"},price_table()
   page.locator('#ac-compare button[data-ac-mode=shelf]').click()
   assert price_table()=={"Aesop":"$49.00","Softsoap":"$1.29","Dial":"$2.49","Method":"$3.89","Mrs. Meyer's":"$5.29"},price_table()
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
finally:server.shutdown()
print(json.dumps(out,indent=2))
Path('qa-r6.json').write_text(json.dumps(out,indent=2))
