"""Director gate for the original Aesoap plate — motion, language and fallback."""
import os
from pathlib import Path
import re
import sys
from PIL import Image, ImageChops
from playwright.sync_api import expect,sync_playwright

base=sys.argv[1]
engine=os.environ.get("AESOAP_BROWSER","chromium")
executable=os.environ.get("AESOAP_BROWSER_EXECUTABLE")
opts={"executable_path":executable} if executable else {}
if engine=="chromium" and executable:
    opts["args"]=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]
out=Path(os.environ.get("AESOAP_ROOM_SCREENSHOTS","/tmp/aesoap-director-qa"))
out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw, getattr(pw,engine).launch(**opts) as browser:
    for width,height in [(1440,900),(768,950),(390,844),(320,760)]:
        p=browser.new_page(viewport={"width":width,"height":height},reduced_motion="no-preference")
        errors=[]
        load=[]
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.on("request",lambda req: load.append(req.url))
        p.goto(base,wait_until="domcontentloaded")
        p.locator("#plate").evaluate("im=>im.decode()")
        assert p.locator("html").get_attribute("lang")=="en"
        assert not re.search(r"[\u3400-\u9fff]",p.locator("body").inner_text())
        assert not p.evaluate("document.documentElement.scrollWidth>innerWidth+1")
        assert not any("jiangnan" in url.lower() for url in load),load
        stage=p.locator("#stage")
        camera=p.locator("#camera")
        p.wait_for_timeout(350)
        if engine=="chromium" or camera.is_visible():
            expect(camera).to_be_visible(timeout=8000)
            assert stage.evaluate("e=>e.dataset.progress") is not None
            for step,value in [("start",0),("middle",.5),("end",1),("reverse",0)]:
                p.evaluate("""n=>{const a=document.getElementById('journey'),b=document.getElementById('stage');
                    window.scrollTo(0,Math.round((a.offsetHeight-b.offsetHeight)*n));}""",value)
                expect(stage).to_have_attribute("data-progress",re.compile(r"^0\.0") if value==0 else re.compile(r"^(?:0\.[45]|0\.99|1\.)"))
                p.wait_for_timeout(95)
                assert abs(float(stage.get_attribute("data-progress"))-value)<.01
                assert p.locator("#shot-title").inner_text()=="A Quiet Approach"
                p.screenshot(path=out/f"{engine}-{width}-{step}.png")
            # Exclude the bottom status/control overlay, which can re-rasterize after scroll.
            # Require the composed photograph region itself to reset bit-for-bit.
            crop=(0,0,width,int(height*.87))
            start,end=(Image.open(out/f"{engine}-{width}-{step}.png").convert("RGB").crop(crop) for step in ("start","reverse"))
            assert ImageChops.difference(start,end).getbbox() is None
            p.get_by_role("button",name="Still view").click()
            expect(camera).to_be_hidden()
            expect(p.locator("#plate")).to_be_visible()
            p.get_by_role("button",name="Enable camera").click()
            expect(camera).to_be_visible()
        else:
            expect(p.locator("#plate")).to_be_visible()
            print(engine,width,"WebGL not available; original poster fallback verified",flush=True)
        p.get_by_role("link",name="Continue to the library").focus()
        p.keyboard.press("Enter")
        expect(p.locator("#reading")).to_be_in_viewport()
        assert not errors,errors
        p.close()

        p=browser.new_page(viewport={"width":width,"height":height},reduced_motion="reduce")
        p.goto(base,wait_until="domcontentloaded")
        p.locator("#plate").evaluate("im=>im.decode()")
        expect(p.locator("#camera")).to_be_hidden()
        expect(p.locator("#plate")).to_be_visible()
        expect(p.get_by_role("link",name="Continue to the library")).to_be_visible()
        p.close()
        print(engine,width,"original plate, English, motion/fallback, keyboard and reduced motion verified",flush=True)
