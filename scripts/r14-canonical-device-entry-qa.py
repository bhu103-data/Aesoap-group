from pathlib import Path
import functools,http.server,threading,json
from playwright.sync_api import sync_playwright
site=Path('site').resolve()
release=json.loads((site/'release.json').read_text())
rev=release['public_revision']
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(site))
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
out=[]
try:
 with sync_playwright() as pw:
  for engine in ['chromium','webkit']:
   browser=pw.webkit.launch() if engine=='webkit' else pw.chromium.launch(channel='chrome')
   for w,h in [(1440,900),(768,1024),(390,844),(414,896)]:
    opts={'viewport':{'width':w,'height':h}}
    if engine=='webkit' and w==414:
     opts.update(pw.devices['iPhone 11 Pro Max'])
     opts.pop('default_browser_type',None)
    ctx=browser.new_context(**opts)
    page=ctx.new_page()
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for entry,anchor in [('', '#ac-home'),('?utm_source=qa#intro','#ac-home'),('?release=281-r1#ac-home','#ac-home'),('?release=old&utm_source=qa#ac-craft','#ac-craft')]:
     page.goto(base+entry,wait_until='load')
     page.wait_for_function("v=>document.documentElement.dataset.aesoapRelease===v&&new URL(location.href).searchParams.get('release')===v",arg=rev)
     assert page.evaluate("()=>location.hash")==anchor
     assert page.locator('meta[name=aesoap-home-revision]').get_attribute('content')==rev
     if 'utm_source' in entry:
      assert page.evaluate("()=>new URL(location.href).searchParams.get('utm_source')")=='qa'
     assert not page.evaluate("()=>document.documentElement.scrollWidth>innerWidth+2")
    page.goto(base+'?release=281-r1#intro',wait_until='load')
    hero=page.locator('#art-catalogue .ac-hero')
    photo=hero.locator('.r7-frame .ac-concept-scene')
    photo.evaluate("(i)=>i.decode()")
    assert photo.evaluate("(i)=>i.naturalWidth>=1600")
    hero.scroll_into_view_if_needed()
    assert hero.locator('.r8-bag-trigger').is_visible()
    assert hero.locator('.r11-landscape').is_visible()
    assert hero.locator('#r9-insect').count()==1
    hero.locator('.r8-bag-trigger').click()
    dlg=page.locator('#r8-bag-dialog')
    assert dlg.is_visible()
    dlg.locator('.r8-close').click()
    assert not dlg.is_visible()
    page.locator('.r12-detail-trigger').click()
    product=page.locator('#r12-product-dialog')
    assert product.is_visible()
    product.locator('img').evaluate("(i)=>i.decode()")
    assert product.locator('img').evaluate("(i)=>i.naturalWidth>0")
    page.screenshot(path=f'qa-entry-{engine}-{w}-product.png')
    product.locator('.r12-close').click()
    hero.scroll_into_view_if_needed()
    page.screenshot(path=f'qa-entry-{engine}-{w}-home.png')
    page.emulate_media(reduced_motion='reduce')
    assert hero.locator('.r11-landscape').is_visible()
    assert not errors,errors
    out.append({'engine':engine,'width':w,'release':rev,'entries':4,'bag':True,'product':True,'static_rockery':True})
    ctx.close()
   browser.close()
finally:
 server.shutdown()
Path('qa-entry.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
