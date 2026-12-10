from pathlib import Path
import functools,http.server,threading,json
from playwright.sync_api import sync_playwright
site=Path('site').resolve();release=json.loads((site/'release.json').read_text())
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(site)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
results=[]
try:
 with sync_playwright() as pw:
  browser=pw.webkit.launch()
  for w,h in [(1440,900),(768,1024),(390,844),(414,896)]:
   opts={'viewport':{'width':w,'height':h},'reduced_motion':'no-preference'}
   if w==414:
    opts.update(pw.devices['iPhone 11 Pro Max']);opts.pop('default_browser_type',None)
   ctx=browser.new_context(**opts);page=ctx.new_page();errors=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(base+'?release=281-r1&utm_source=qa#intro',wait_until='load')
   page.wait_for_function("(rev)=>location.hash==='#ac-home'&&new URL(location.href).searchParams.get('release')===rev",arg=release['entry_revision'])
   assert page.evaluate("()=>new URL(location.href).searchParams.get('utm_source')==='qa'")
   hero=page.locator('#art-catalogue .ac-hero');study=page.locator('.r20-reading-study')
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero')?.dataset.r7Active==='true'")
   assert hero.locator('.r8-motion-toggle,[data-animation-control]').count()==0
   page.screenshot(path=f'qa-r29-webkit-{w}-home.png')
   study.scroll_into_view_if_needed()
   page.wait_for_function("()=>{const f=document.querySelector('.r20-reading-study'),e=f?.querySelector('.r22-page');return f?.classList.contains('r20-reading-active')&&e&&getComputedStyle(e).animationPlayState==='running'}")
   page.screenshot(path=f'qa-r29-webkit-{w}-reader.png')
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>{const f=document.querySelector('.r20-reading-study'),e=f?.querySelector('.r22-page');return !f?.classList.contains('r20-reading-active')&&e&&getComputedStyle(e).animationPlayState==='paused'}")
   study.scroll_into_view_if_needed()
   page.wait_for_function("()=>getComputedStyle(document.querySelector('.r20-reading-study .r22-page')).animationPlayState==='running'")
   page.emulate_media(reduced_motion='reduce')
   page.wait_for_function("()=>getComputedStyle(document.querySelector('.r20-reading-study .r22-page')).animationName==='none'")
   page.emulate_media(reduced_motion='no-preference')
   page.wait_for_function("()=>getComputedStyle(document.querySelector('.r20-reading-study .r22-page')).animationPlayState==='running'")
   assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2")
   assert not errors,errors
   results.append({'engine':'WebKit','width':w,'entry':release['entry_revision'],'reader_resume':True,'offscreen_pause':True,'reduced_motion':True,'page_errors':errors})
   ctx.close()
  browser.close()
finally:server.shutdown()
Path('qa-r29-webkit.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
