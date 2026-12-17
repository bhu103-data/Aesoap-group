"""Check the actual folio and compare cold-start image requests against v1."""
import json
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

baseline, candidate = sys.argv[1:3]
out = Path(os.environ.get("AESOAP_FOLIO_SCREENSHOTS", "/tmp/aesoap-folio"))
out.mkdir(parents=True, exist_ok=True)
engine = os.environ.get("AESOAP_BROWSER", "chromium")
exe = os.environ.get("AESOAP_BROWSER_EXECUTABLE")
settings = {"executable_path": exe} if exe else {}
if engine == "chromium" and exe:
    settings["args"] = ["--disable-gpu", "--no-sandbox"]

def rgb(css):
    return [int(x) for x in re.findall(r"\d+", css)[:3]]

def luminance(color):
    values = [x / 255 for x in rgb(color)]
    return sum(w * (v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4)
               for w, v in zip((.2126, .7152, .0722), values))

def contrast(fg, bg):
    low, high = sorted((luminance(fg), luminance(bg)))
    return (high + .05) / (low + .05)

def snapshot(browser, base, width, height, verify=False):
    page = browser.new_page(viewport={"width": width, "height": height}, reduced_motion="reduce")
    errors = []
    responses = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("response", lambda response: responses.append((response.status, response.url)))
    page.goto(base, wait_until="domcontentloaded")
    page.wait_for_function("document.documentElement.dataset.aesoapBoot==='ready'")
    page.locator(".r7-frame .ac-concept-scene").evaluate("i => i.decode()")
    page.wait_for_timeout(450)
    performance = page.evaluate("""() => ({
      hero: document.querySelector('.r7-frame .ac-concept-scene').fetchPriority,
      media: performance.getEntriesByType('resource').filter(
        t => new URL(t.name).pathname.startsWith('/media/') && t.transferSize > 0
      ).map(t => [new URL(t.name).pathname,t.transferSize])
    })""")
    assert performance["hero"] == "high"
    assert any("home-reading-plate-r7.webp" in src for src, _ in performance["media"])
    structure = page.evaluate("""() => {
      const ids=['ac-home','ac-craft','ac-compare','ac-library','ac-finale','site-opening',
                 'intro','compare','retail','parody','value','reviews','audience',
                 ...Array.from({length:11},(_,i)=>'wl-'+(i+1))];
      return ids.map(id=>{const e=document.getElementById(id);
        return [id,...[...e.querySelectorAll('h1,h2,h3')].map(x=>x.textContent.trim())];
      });
    }""")
    if verify:
        page.locator(".skip-link").focus()
        page.keyboard.press("Enter")
        assert page.evaluate("document.activeElement.id") == "web-story"
        film = page.locator("#parody .web-chapter .vd-copy .web-scene-title")
        colors = film.evaluate("""e => [getComputedStyle(e).color,
                         getComputedStyle(e.closest('.web-chapter')).backgroundColor]""")
        assert contrast(*colors) >= 4.5, colors
        context = page.locator("#parody .film-studio-context")
        assert context.is_visible()
        context_colors = context.evaluate("""e => [getComputedStyle(e).color,
                    getComputedStyle(e.closest('.web-chapter')).backgroundColor]""")
        assert contrast(*context_colors) >= 4.5, context_colors
        for name in ["ac-craft","ac-compare","parody","ac-library","wl-4","wl-7","wl-11","footer"]:
            element = page.locator("footer.footer" if name=="footer" else "#"+name).first
            element.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
            element.locator("img:visible").evaluate_all(
                "async imgs=>{for(const i of imgs){i.loading='eager';await i.decode()}}"
            )
            assert not page.evaluate("document.documentElement.scrollWidth > innerWidth + 2"), (width,name)
            page.screenshot(path=out/f"{width}-{name}.jpg",type="jpeg",quality=80)
        footer = page.get_by_role("navigation",name="Return to the folio")
        footer.get_by_role("link",name="Chapter index").focus()
        page.keyboard.press("Enter")
        page.wait_for_function("location.hash === '#aesoap-chapters'")
        assert page.evaluate("document.activeElement.id") == "aesoap-chapters"
        footer.get_by_role("link",name="Campaign proposal").click()
        page.wait_for_function("location.hash === '#wl-7'")
        footer.get_by_role("link",name="Back to top").click()
        page.wait_for_function("location.hash === '#ac-home'")
        assert page.locator("template[id^='wl-original']").count() == 11
        assert page.locator("#site-opening .v150-set").get_attribute("loading") == "lazy"
        assert page.locator("#intro .vd-art").first.get_attribute("loading") == "lazy"
        assert not errors, errors
        broken = [url for status,url in responses if status >= 400 and url.startswith(base)]
        assert not broken, broken
        print(width, "film contrast", round(contrast(*colors),2), flush=True)
    page.close()
    return structure, performance

with sync_playwright() as pw, getattr(pw,engine).launch(**settings) as browser:
    for w,h in [(1440,900),(768,950),(390,844),(320,760)]:
        old, before = snapshot(browser,baseline,w,h)
        new, after = snapshot(browser,candidate,w,h,verify=True)
        assert old == new
        if engine == "chromium":
            before = dict(before["media"])
            after = dict(after["media"])
            # Native lazy-load windows and completion times differ by browser
            # and viewport. These sample totals are diagnostics, not a gate.
            print(json.dumps({"width":w,"old_requests":len(before),"new_requests":len(after),
                              "old_bytes":sum(before.values()),"new_bytes":sum(after.values())}),flush=True)
