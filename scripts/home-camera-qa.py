"""Check the assembled homepage before Pages upload. Keep review images outside site/."""
from hashlib import sha256
from pathlib import Path
import json
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright, expect

site = Path('site').resolve()
release = json.loads((site/'release.json').read_text())
original = json.loads(Path('aesoap-release.json').read_text())
digest = lambda path: sha256(path.read_bytes()).hexdigest()
assert release['immersive_room_revision'] == 'shot-01-desktop-home'
assert digest(site/'index.html') == release['index_sha256']
assert digest(site/release['film']) == release['film_sha256']
assert digest(site/original['caption']) == original['caption_sha256']
assert (site/original['caption']).read_bytes().count(b'-->') == 28
assert digest(site/'media/home-reading-plate-r7.webp') == release['homepage_plate_sha256']
html = (site/'index.html').read_text()
assert len(re.findall(r'<template[^>]+id="wl-original-\d+"', html)) == 11
assert 'aesoap-room-entry-link' not in html and html.count('id="reading-room-camera"') == 1
assert html.count(release['film']) == 3 and 'frame-time' not in html

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source,outputfile)
        except (BrokenPipeError, ConnectionResetError):
            pass

def click(page, label):
    b = page.get_by_role('button', name=label, exact=True)
    expect(b).to_be_visible()
    rect = b.bounding_box()
    assert rect and rect['height'] >= 40
    page.mouse.click(rect['x']+rect['width']/2,rect['y']+rect['height']/2)

def review(browser, base, width, height, reduce=False):
    errors=[]
    page=browser.new_page(viewport={'width':width,'height':height},
        reduced_motion='reduce' if reduce else 'no-preference')
    page.on('pageerror', lambda e:errors.append(str(e)))
    page.on('response', lambda r:errors.append([r.status,r.url]) if r.status>=400 and r.url.startswith(base) else None)
    page.goto(base,wait_until='load')
    page.wait_for_function("""()=>{const p=document.querySelector('#ac-home .r7-frame .ac-concept-scene');
      return p?.complete && p.naturalWidth===1672 && p.naturalHeight===941}""")
    assert page.locator('template[id^=wl-original-]').count()==11
    expect(page.locator('#aesoap-chapters')).to_be_attached()
    expect(page.locator('#ac-home .ac-cta')).to_have_attribute('href','#parody')
    assert page.locator('#ac-compare .ac-product').count()==5
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    shot = 'qa-r6-room-'+str(width)+('-still' if reduce else '')
    if reduce or width<1050:
        expect(page.locator('#room-track')).to_have_count(0)
        expect(page.locator('#ac-home .ac-concept-scene').first).to_be_visible()
        page.screenshot(path=shot+'-original.png')
    else:
        path=page.locator('#room-track')
        expect(path).to_be_visible()
        assert path.locator('iframe').count()==0
        expect(path.locator('canvas')).to_have_count(2)
        assert path.locator('canvas').first.evaluate('(c)=>c.width>800 && c.height>360')
        controls=path.locator('.rr-stops button')
        assert controls.all_text_contents()==['Entrance','Reading chair','Stone table']
        expect(controls.first).to_have_attribute('aria-current','true')
        page.screenshot(path=shot+'-start.png')
        if width==1440:
            click(page,'Walk in')
            page.wait_for_function("""()=>document.querySelector('.rr-play').textContent==='Pause'
                && document.querySelector('.rr-progress').style.transform!=='scaleX(0)'""")
            click(page,'Pause')
            expect(page.locator('.rr-play')).to_have_text('Continue')
            click(page,'Continue')
            expect(page.locator('.rr-play')).to_have_text('Walk back', timeout=16000)
            page.screenshot(path=shot+'-table.png')
            click(page,'Reading chair')
            expect(page.locator('.rr-play')).to_have_text('Continue',timeout=10000)
            expect(controls.nth(1)).to_have_attribute('aria-current','true')
            page.screenshot(path=shot+'-chair.png')
            y=page.evaluate('scrollY')
            assert y>100 and abs(path.locator('#ac-home').bounding_box()['y']-page.locator('body>header').bounding_box()['height'])<3
            page.mouse.move(880,430)
            page.mouse.down()
            page.mouse.move(610,430,steps=8)
            page.mouse.up()
            assert page.evaluate('scrollY')==y
            page.keyboard.press('Escape')
            click(page,'Still view')
            expect(controls.first).to_be_hidden()
            click(page,'Return to motion')
            expect(controls.nth(1)).to_have_attribute('aria-current','true')
            click(page,'Entrance')
            expect(page.locator('.rr-play')).to_have_text('Walk in',timeout=13000)
            assert page.evaluate('scrollY')<3
            page.mouse.move(740,470)
            page.mouse.wheel(0,460)
            page.wait_for_function('()=>scrollY>400')
            expect(page.locator('.rr-play')).to_have_text('Continue')
            page.mouse.wheel(0,-800)
            expect(page.locator('.rr-play')).to_have_text('Walk in')
            page.get_by_role('link',name='Skip to chapters',exact=True).click()
            page.wait_for_function("()=>location.hash==='#aesoap-chapters' && document.getElementById('aesoap-chapters').getBoundingClientRect().top<200")
            assert page.evaluate("document.activeElement.id==='aesoap-chapters'")
            page.keyboard.press('Home')
            page.wait_for_function('()=>scrollY<2')
            expect(page.locator('.rr-play')).to_have_text('Walk in')
            page.emulate_media(reduced_motion='reduce')
            expect(path).to_have_count(0)
            page.emulate_media(reduced_motion='no-preference')
            expect(path).to_have_count(1)
            page.locator('body > header [data-aesoap-global-bag]').first.click()
            expect(page.locator('#r8-bag-dialog')).to_be_visible()
            page.get_by_role('button',name='Close bag',exact=True).click()
            page.locator('#ac-home .ac-cta').click()
            page.wait_for_function("()=>location.hash==='#parody'")
            video=page.locator('#parody .vd-film video').first
            video.evaluate('(v)=>{v.muted=true;return v.play()}')
            page.wait_for_function("()=>document.querySelector('#parody .vd-film video').currentTime>.4",timeout=18000)
            assert video.evaluate('(v)=>{v.pause();return v.videoWidth===1920&&v.videoHeight===1080&&Math.abs(v.duration-48.55)<.1}')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    assert not errors, errors
    page.close()
    return {'width':width,'height':height,'reduced_motion':reduce,'errors':errors}

if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(site))) as server:
        server.daemon_threads=True
        Thread(target=server.serve_forever,daemon=True).start()
        base='http://127.0.0.1:'+str(server.server_port)+'/'
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch(channel='chrome')
                results=[review(browser,base,w,h,r) for w,h,r in [
                    (1440,900,False),(1366,768,False),(1920,1080,False),(2560,1080,False),
                    (1440,900,True),(768,1024,False),(390,844,False)]]
                browser.close()
            print('Desktop room, controls, chapters and fallback verified',results)
            Path('qa-r6-room.json').write_text(json.dumps(dict(index_sha256=release['index_sha256'],checks=results),indent=2))
        finally:
            server.shutdown()
