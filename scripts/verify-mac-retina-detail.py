"""Supplementary Retina source-resolution and animation-cadence audit.

Run against an already assembled candidate site:
    python scripts/verify-mac-retina-detail.py site
Requires playwright and its WebKit browser. Does not deploy, change assets,
or certify a physical 120 Hz display. rAF intervals are browser callbacks,
not direct panel scanout or guaranteed presented frames.
"""
import functools
import hashlib
import http.server
import json
import sys
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

site = Path(sys.argv[1] if len(sys.argv) > 1 else "site").resolve()
manifest = json.loads((site / "release.json").read_text(encoding="utf-8"))
assert hashlib.sha256((site / "index.html").read_bytes()).hexdigest() == manifest["index_sha256"]
revision = manifest.get("mac_retina_composite_revision", "")
assert revision in {"r60.2-decorative-svg-scroll-suspension", "r60.3-visibility-only-scroll-suspension"}, revision
out = Path("mac-retina-detail-evidence")
out.mkdir(exist_ok=True)
report = {"index_sha256": manifest["index_sha256"], "physical_120hz_verified": False, "composite_revision": revision, "viewports": []}
server = http.server.ThreadingHTTPServer(
    ("127.0.0.1", 0),
    functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site)),
)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"

PIXELS = """i=>{
const s=getComputedStyle(i), r=i.getBoundingClientRect();
const n=x=>parseFloat(x)||0;
const w=i.clientWidth-n(s.paddingLeft)-n(s.paddingRight),h=i.clientHeight-n(s.paddingTop)-n(s.paddingBottom);
const nw=i.naturalWidth,nh=i.naturalHeight;
if(!nw||!nh||!w||!h)return null;
const k=s.objectFit==='cover'?Math.max(w/nw,h/nh):s.objectFit==='contain'?Math.min(w/nw,h/nh):s.objectFit==='scale-down'?Math.min(1,w/nw,h/nh):s.objectFit==='none'?1:null;
const cw=k===null?w:nw*k,ch=k===null?h:nh*k;
const scaleX=r.width/i.offsetWidth,scaleY=r.height/i.offsetHeight;
const needed=[Math.ceil(cw*scaleX*devicePixelRatio),Math.ceil(ch*scaleY*devicePixelRatio)];
return {src:i.currentSrc.split('/').pop(),native:[nw,nh],cssContent:[cw,ch],neededDevicePixels:needed,coverage:Math.min(nw/needed[0],nh/needed[1]),fit:s.objectFit,dpr:devicePixelRatio};
}"""
CADENCE = """async()=>{const frames=[];let start,last;
await new Promise(resolve=>{function frame(t){if(start===undefined){start=last=t}else{frames.push(t-last);last=t}
if(t-start<1500)requestAnimationFrame(frame);else resolve()}requestAnimationFrame(frame)});
const a=frames.slice().sort((x,y)=>x-y),q=p=>a[Math.floor((a.length-1)*p)];
return {samples:a.length,p50:q(.5),p95:q(.95),max:a.at(-1),over8_33ms:a.filter(x=>x>8.34).length,over16_67ms:a.filter(x=>x>16.68).length,over50ms:a.filter(x=>x>50).length};
}"""

try:
    with sync_playwright() as pw:
        browser = pw.webkit.launch()
        report["webkit_version"] = browser.version
        for w, h in [(1440, 900), (1280, 800), (1024, 768)]:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(base, wait_until="load")
            page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'")
            page.locator("#ac-home").evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
            page.wait_for_timeout(350)
            hero = page.locator(".r7-frame .ac-concept-scene")
            hero.evaluate("i=>i.decode()")
            pixels = hero.evaluate(PIXELS)
            assert pixels and pixels["fit"] == "contain" and pixels["dpr"] == 2, pixels
            idle = [page.evaluate(CADENCE) for _ in range(3)]
            page.screenshot(path=str(out / f"home-{w}-retina.png"))
            # Measure actual scroll flag and visual state without faking the flag.
            origin = page.evaluate("scrollY")
            scroll_state = page.evaluate("""async origin=>{const result=[];
              for(let j=1;j<=12;j++){scrollTo({top:origin+j*24,behavior:"instant"});await new Promise(r=>requestAnimationFrame(r));const s=document.querySelector('.ac-hero .r8-scene'),p=document.querySelector('.r7-frame .ac-concept-scene');result.push({scrolling:document.documentElement.dataset.aesoapScrolling==='true',overlayOpacity:getComputedStyle(s).opacity,overlayVisibility:getComputedStyle(s).visibility,plateVisibility:getComputedStyle(p).visibility})}return result}""", origin)
            active = [x for x in scroll_state if x["scrolling"]]
            assert active and all(x["plateVisibility"] == "visible" for x in active), scroll_state
            if w >= 1050:
                if revision.startswith("r60.3"):
                    assert all(x["overlayVisibility"] == "hidden" for x in active), scroll_state
                else:
                    assert all(x["overlayOpacity"] == "0" for x in active), scroll_state
            page.wait_for_function("()=>document.documentElement.dataset.aesoapScrolling!=='true'", timeout=5000)
            page.locator("#ac-home").evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
            page.wait_for_timeout(350)
            page.wait_for_function("()=>Number(getComputedStyle(document.querySelector('.ac-hero .r8-scene')).opacity)>.9&&getComputedStyle(document.querySelector('.ac-hero .r8-scene')).visibility==='visible'", timeout=5000)
            restored = [page.evaluate(CADENCE) for _ in range(3)]
            # Measure actual CSS animation timeline advancement, not just CSS declarations.
            wing = page.locator("#r9-insect .r9-near")
            wing_motion = wing.evaluate("""async e=>{const a=e.getAnimations().find(x=>x.playState==='running');if(!a)return {running:false};const before=a.currentTime;await new Promise(r=>setTimeout(r,300));return {running:a.playState==='running',advancedMs:a.currentTime-before}}""")
            assert wing_motion["running"] and wing_motion["advancedMs"] > 0, wing_motion
            page.emulate_media(reduced_motion="reduce")
            page.wait_for_function("()=>document.documentElement.dataset.aesoapPageActive==='false'")
            reduced = page.locator(".ac-hero .r8-scene").evaluate("e=>getComputedStyle(e).display")
            assert reduced == "none", reduced
            assert not errors, errors
            report["viewports"].append({"viewport":[w,h],"hero_pixel_density":pixels,"idle_raf":idle,"after_scroll_raf":restored,"wing_timeline":wing_motion,"active_scroll_samples":active,"reduced_motion":reduced,"errors":errors})
            (out/"report.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
            page.close()
        browser.close()
finally:
    server.shutdown()
print(json.dumps(report, indent=2))
