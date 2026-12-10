from pathlib import Path
import functools,http.server,threading,json,io
from PIL import Image,ImageChops,ImageStat
from playwright.sync_api import sync_playwright
site=Path('site').resolve();release=json.loads((site/'release.json').read_text());rev=release['public_revision']
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(site))
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler);threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
out=[]
try:
 with sync_playwright() as pw:
  for engine in ['chromium','webkit']:
   browser=pw.webkit.launch() if engine=='webkit' else pw.chromium.launch(channel='chrome')
   for w,h in [(1440,900),(768,1024),(390,844),(414,896)]:
    opts={'viewport':{'width':w,'height':h}}
    if engine=='webkit' and w==414:
     opts.update(pw.devices['iPhone 11 Pro Max']);opts.pop('default_browser_type',None)
    context=browser.new_context(**opts)
    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    for entry in ['', '?utm_source=chatgpt.com#intro','?release=281-r1#ac-home']:
     page.goto(base+entry,wait_until='load')
     page.wait_for_function("()=>{const h=document.querySelector('#art-catalogue .ac-hero'),i=h?.querySelector('.r7-frame img');return h?.dataset.release&&i?.complete&&i.naturalWidth>=1600}")
     page.wait_for_timeout(1200)
     assert page.evaluate("(v)=>new URL(location.href).searchParams.get('release')===v",rev)
     assert page.evaluate("()=>location.hash==='#ac-home'")
     if 'utm_source' in entry:assert page.evaluate("()=>new URL(location.href).searchParams.get('utm_source')==='chatgpt.com'")
     assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2")
    hero=page.locator('#art-catalogue .ac-hero')
    hero.scroll_into_view_if_needed()
    layer=hero.locator('.r11-light-layer')
    assert layer.count()==1 and layer.is_visible()
    assert hero.locator('.r8-bag-trigger').is_visible() and hero.locator('.ac-cta').is_visible()
    assert hero.locator('.r7-frame img').first.get_attribute('src')==release['homepage_plate_path']
    page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero')?.dataset.r7Active==='true'")
    # Sample real rendered scene pixels, holding the photograph geometry fixed.
    # Disable unrelated moving layers only during this diagnostic screenshot.
    freeze=page.add_style_tag(content='#art-catalogue .r8-scene,#art-catalogue .ac-photo-shadow{visibility:hidden!important}')
    photo=hero.locator('.r7-frame .ac-concept-scene')
    before=photo.bounding_box()
    page.evaluate("()=>{document.querySelectorAll('.r11-light-layer *').forEach(e=>e.getAnimations().forEach(a=>{a.pause();a.currentTime=0}))}")
    a=hero.screenshot(path=f'qa-light-{engine}-{w}-a.png')
    page.evaluate("()=>{document.querySelectorAll('.r11-light-layer *').forEach(e=>e.getAnimations().forEach(a=>{a.currentTime=11000}))}")
    b=hero.screenshot(path=f'qa-light-{engine}-{w}-b.png')
    after=photo.bounding_box()
    assert before==after,(before,after)
    diff=ImageChops.difference(Image.open(io.BytesIO(a)).convert('RGB'),Image.open(io.BytesIO(b)).convert('RGB'))
    hist=diff.convert('L').histogram();changed=sum(hist[4:]);assert changed>100,(engine,w,changed)
    assert changed/(diff.width*diff.height)<.55,(engine,w,changed)
    freeze.evaluate('(e)=>e.remove()')
    page.evaluate("()=>{document.querySelectorAll('.r11-light-layer *').forEach(e=>e.getAnimations().forEach(a=>a.play()))}")
    hero.locator('.r8-motion-toggle').click()
    assert layer.locator('.r11-sun-gain').evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
    hero.locator('.r8-motion-toggle').click()
    # All new homepage controls must work in both actual browser engines.
    nav=page.locator('header .r16-nav a')
    assert nav.count()==4
    assert nav.evaluate_all("(a)=>a.every(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.left>=0&&r.right<=innerWidth+1})")
    page.locator('header [data-r16-search]').click()
    assert page.locator('#r16-search').is_visible()
    page.locator('#r16-query').fill('film')
    assert page.locator('#r16-search li:visible').count()==1
    page.locator('#r16-search .r16-close').click()
    hero.locator('.r16-primary').click()
    assert page.locator('#r12-product-dialog').is_visible()
    page.locator('#r12-product-dialog .r12-close').click()
    page.locator('header [data-r16-bag]').click()
    assert page.locator('#r8-bag-dialog').is_visible()
    page.locator('#r8-bag-dialog .r8-close').click()
    hero.scroll_into_view_if_needed()
    page.screenshot(path=f'qa-light-{engine}-{w}-home.png')
    page.emulate_media(reduced_motion='reduce');assert not layer.is_visible()
    assert not errors,errors
    out.append({'engine':engine,'width':w,'revision':rev,'changed_pixels':changed,'static_photo_geometry':True,'entry_sync':True})
    context.close()
   browser.close()
finally:server.shutdown()
Path('qa-light.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
