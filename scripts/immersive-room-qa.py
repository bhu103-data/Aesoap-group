"""Check actual first-person camera position, controls, and still mode."""
import os
from pathlib import Path
import sys
from playwright.sync_api import expect,sync_playwright

base=sys.argv[1]
engine=os.environ.get('AESOAP_BROWSER','chromium')
exe=os.environ.get('AESOAP_BROWSER_EXECUTABLE')
opts={'executable_path':exe} if exe else {}
if exe and engine=='chromium':opts['args']=['--no-sandbox','--disable-gpu']
out=Path(os.environ.get('AESOAP_ROOM_SCREENSHOTS','/tmp/aesoap-room-qa'))
out.mkdir(exist_ok=True,parents=True)
with sync_playwright() as pw, getattr(pw,engine).launch(**opts) as browser:
    for width,height in [(1440,900),(768,950),(390,844),(320,760)]:
        normal=browser.new_page(viewport={'width':width,'height':height}, reduced_motion='no-preference')
        errors=[]
        normal.on('pageerror',lambda e: errors.append(str(e)))
        normal.goto(base,wait_until='domcontentloaded')
        scene=normal.locator('#stage')
        expect(scene).to_be_visible()
        p0=scene.evaluate("n=>[getComputedStyle(n.querySelector('.lattice-left')).transform,getComputedStyle(n.querySelector('.hall')).transform]")
        for i,val in enumerate(('循光入室','案上的琥珀','留一页给自己'),start=1):
            link=normal.locator(f'a[data-beat="{i-1}"]')
            link.focus();normal.keyboard.press('Enter')
            expect(scene).to_have_attribute('data-beat',str(i))
            expect(normal.locator('#shot-title')).to_have_text(val)
            expect(link).to_have_attribute('aria-current','step')
            normal.locator('img.hall-image').evaluate("im=>im.decode()")
            if i==2: normal.locator('.amber-picture').evaluate("im=>im.decode()")
            assert normal.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
            normal.screenshot(path=out/f'{width}-shot-{i}.jpg',type='jpeg',quality=80)
        p1=scene.evaluate("n=>[getComputedStyle(n.querySelector('.lattice-left')).transform,getComputedStyle(n.querySelector('.hall')).transform]")
        assert p0[0]!=p1[0] and p0[1]!=p1[1] and p1[0]!=p1[1],(p0,p1)
        normal.locator('a[data-beat="0"]').focus();normal.keyboard.press('Enter')
        expect(scene).to_have_attribute('data-beat','1')
        p2=scene.evaluate("n=>[getComputedStyle(n.querySelector('.lattice-left')).transform,getComputedStyle(n.querySelector('.hall')).transform]")
        assert p0==p2,(p0,p2)
        normal.locator('#room-mode').click()
        expect(scene).not_to_be_visible()
        expect(normal.locator('.room-stills article')).to_have_count(3)
        normal.locator('#room-mode').click()
        expect(scene).to_be_visible()
        normal.locator('.room-forward').click()
        expect(normal.locator('#exit-room')).to_be_in_viewport()
        assert not errors,errors
        normal.close()
        reduced=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
        reduced.goto(base,wait_until='domcontentloaded')
        expect(reduced.locator('#stage')).not_to_be_visible()
        expect(reduced.locator('#room-mode')).not_to_be_visible()
        for n in reduced.locator('.room-stills article').all():expect(n).to_be_visible()
        assert reduced.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
        reduced.close()
        print(engine,width,'independent camera planes, reverse, keyboard/skip and static mode passed',flush=True)
