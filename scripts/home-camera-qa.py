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

def portfolio(browser, base, width, height, reduce=False):
    """Verify the shareable entry as well as the ordinary site entry."""
    page = browser.new_page(viewport={'width':width, 'height':height},
                            reduced_motion='reduce' if reduce else 'no-preference')
    errors = []
    page.on('pageerror', lambda e:errors.append(str(e)))
    page.on('response', lambda r:errors.append([r.status,r.url]) if r.status>=400 and r.url.startswith(base) else None)
    page.goto(base+'#case-study', wait_until='load')
    book = page.locator('#study-book')
    opener = page.locator('#study-open')
    expect(book).to_be_visible()
    expect(book).to_have_attribute('data-sheet','0')
    assert page.evaluate("""() => document.documentElement.scrollWidth<=innerWidth+1 &&
        [...document.querySelectorAll('body>header :is(.brand,#study-open,.r22-global-tools)')]
        .every((node,i,all)=>{const r=node.getBoundingClientRect();
          return r.width>0 && r.left>=0 && r.right<=innerWidth+1 &&
              (!i || r.left>=all[i-1].getBoundingClientRect().right-1)})""")
    def check_sheet(i):
        expect(book).to_have_attribute('data-sheet',str(i))
        assert book.evaluate("d=>d.scrollWidth<=d.clientWidth+1 && d.contains(document.activeElement)")
        if reduce:
            assert book.evaluate("d=>d.getAnimations({subtree:true}).length===0")
        if not reduce:
            page.screenshot(path=f'qa-r6-portfolio-{width}-{i}.png')
    check_sheet(0)
    page.keyboard.press('ArrowRight')
    check_sheet(1)
    for i, (count, change) in enumerate([(37,'$1.27'),(19,'$1.69'),(12,'$2.32'),(9,'$1.39')]):
        button = book.locator('.study-options button').nth(i)
        button.click()
        expect(button).to_have_attribute('aria-pressed','true')
        expect(book.locator('#study-count')).to_have_text(str(count))
        expect(book.locator('#study-total')).to_contain_text(change)
        expect(book.locator('.study-chart i[data-full]')).to_have_count(count)
    scale = book.locator('.study-scale button')
    scale.nth(1).click()
    expect(book.locator('.study-chart')).to_be_hidden()
    expect(book.locator('.study-bars')).to_be_visible()
    expect(scale.nth(1)).to_have_attribute('aria-pressed','true')
    for i,(multiple,gap,unit) in enumerate([
            ('16.9×','$9.22',58),('12.7×','$9.03',77),
            ('7.4×','$8.48',132),('6.9×','$8.37',143)]):
        book.locator('.study-options button').nth(i).click()
        expect(book.locator('#study-multiple')).to_have_text(multiple)
        expect(book.locator('#study-total')).to_contain_text(gap)
        widths=book.locator('.study-bars i').evaluate_all(
            'items=>items.map(i=>new DOMMatrix(i.style.transform).a)')
        assert abs(widths[0]-.98)<.001 and abs(widths[1]-unit/1000)<.001,widths
    if not reduce:
        page.screenshot(path=f'qa-r6-portfolio-{width}-unit.png',animations='disabled')
    book.locator('.study-next').click()
    check_sheet(2)
    expect(book.locator('#study-gap')).to_contain_text('$8.37')
    book.locator('.study-back').click()
    expect(scale.nth(1)).to_have_attribute('aria-pressed','true')
    scale.nth(1).focus()
    page.keyboard.press('ArrowLeft')
    expect(book.locator('.study-chart')).to_be_visible()
    expect(book.locator('#study-count')).to_have_text('9')
    page.keyboard.press('Escape')
    expect(book).to_be_hidden()
    expect(opener).to_be_focused()
    opener.click()
    book.locator('.study-next').click()
    book.locator('a[href="#compare"]').click()
    expect(book).to_be_hidden()
    assert page.evaluate("""()=>location.hash==='#compare' &&
        document.querySelector('#compare .comparison-evidence-r5').open &&
        document.querySelector('#compare .v9-benchmark').selectedIndex===3""")
    if not reduce:
        dialog = page.locator('#library-photo-dialog')
        for chapter,trigger in [('#wl-4','.library-zoom'),('#wl-7','.study-detail')]:
            cards = page.locator(chapter+' .r21-panel')
            expect(cards).to_have_count(3)
            for card in cards.all():
                action = card.locator(trigger)
                image = card.locator('img')
                image.evaluate("i=>{i.loading='eager';return i.decode()}")
                assert image.evaluate("""i=>i.naturalWidth>0 && getComputedStyle(i).objectFit==='contain'
                    && i.getBoundingClientRect().width>0""")
                assert card.locator('figcaption').evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
                action.focus()
                page.keyboard.press('Enter')
                expect(dialog).to_be_visible()
                enlarged = dialog.locator('img')
                enlarged.evaluate("i=>i.decode()")
                assert enlarged.evaluate("i=>i.currentSrc") == image.evaluate("i=>i.currentSrc")
                page.keyboard.press('Escape')
                expect(dialog).to_be_hidden()
                expect(action).to_be_focused()
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    # Enter from a lower chapter to exercise focus restoration and the
    # explicit transition to the camera. Reduced motion never starts a walk.
    opener.click()
    forward=book.locator('.study-next')
    forward.click()
    forward.click()
    tour=width>=1050 and height>=510 and not reduce
    expect(forward).to_have_text('Walk through the room' if tour else 'Explore the site')
    forward.click()
    expect(book).to_be_hidden()
    if tour:
        expect(page.locator('.rr-play')).to_have_text('Pause')
        expect(page.locator('.rr-play')).to_be_focused()
        page.keyboard.press('Escape')
        expect(page.locator('.rr-play')).to_have_text('Continue')
    else:
        expect(page.locator('#room-track')).to_have_count(0)
        assert page.evaluate('scrollY<3')
    assert not errors, errors
    page.close()
    return {'width':width,'height':height,'reduced_motion':reduce,'case_study':True,
            'unit_price':True, 'guided_walk':tour}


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
                results.extend(portfolio(browser,base,w,h,r) for w,h,r in [
                    (1440,900,False),(768,1024,False),(390,844,False),(1440,900,True)])
                browser.close()
            print('Desktop room, controls, chapters and fallback verified',results)
            Path('qa-r6-room.json').write_text(json.dumps(dict(index_sha256=release['index_sha256'],checks=results),indent=2))
        finally:
            server.shutdown()
