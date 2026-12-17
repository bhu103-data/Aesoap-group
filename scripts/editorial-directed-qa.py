"""Check the directed folio without replacing the release suite."""
import os
import sys
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

base = sys.argv[1]
engine = os.environ.get("AESOAP_BROWSER", "chromium")
executable = os.environ.get("AESOAP_BROWSER_EXECUTABLE")
launch = {"executable_path":executable} if executable else {}
if engine == "chromium" and executable:
    launch["args"] = ["--no-sandbox","--disable-gpu"]
out = Path(os.environ.get("AESOAP_DIRECTED_SCREENSHOTS","/tmp/aesoap-directed"))
out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw, getattr(pw,engine).launch(**launch) as browser:
    for width,height in [(1440,900),(768,950),(390,844),(320,760)]:
        page = browser.new_page(viewport={"width":width,"height":height},reduced_motion="reduce")
        errors = []
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(base,wait_until="domcontentloaded")
        page.wait_for_function("document.documentElement.dataset.aesoapBoot==='ready'")
        route = page.get_by_role("navigation",name="The short edition")
        route.wait_for(timeout=5000)
        assert route.get_by_role("link").count() == 3
        assert page.locator(".r38-chapter-nav > a").count() == 7
        route.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
        page.screenshot(path=out/f"{width}-short-edition.jpg")
        route.get_by_role("link",name="The Object",exact=False).focus()
        page.keyboard.press("Enter")
        page.wait_for_function("location.hash==='#ac-craft'")
        exhibition = page.locator("#ac-compare .folio-featured")
        products = exhibition.locator(":scope > .ac-product")
        assert products.count() == 5 and exhibition.locator(":scope > .ac-product:first-child.ac-feature").count() == 1
        exhibition.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
        products.locator(".ac-pack img").evaluate_all("async ns=>{for(const n of ns){n.loading='eager';await n.decode()}}")
        boxes = products.evaluate_all("ns=>ns.map(n=>{const r=n.getBoundingClientRect();return [r.left,r.right,r.top,r.width]})")
        assert all(0<=left<right<=width+1 for left,right,_,_ in boxes), boxes
        assert boxes[0][3] > boxes[1][3], boxes
        detail=exhibition.locator(".r9-atelier-link")
        assert detail.evaluate("e=>getComputedStyle(e).color")=="rgb(255, 241, 217)"
        assert page.locator("#ac-compare .ac-bandcopy .ac-cta").evaluate("e=>getComputedStyle(e).color")=="rgb(255, 241, 217)"
        if width<=1049:
            assert boxes[0][2] < boxes[1][2], boxes
        page.screenshot(path=out/f"{width}-signature.jpg")
        route.get_by_role("link",name="The Ritual",exact=False).click()
        page.wait_for_function("location.hash==='#parody'")
        expect(page.locator(".r38-chapter-nav a[href='#parody']")).to_have_attribute("aria-current","location")
        assert page.locator(".folio-bridge a[href]").count()
        route.get_by_role("link",name="The Community",exact=False).click()
        page.wait_for_function("location.hash==='#wl-7'")
        ways = page.get_by_role("navigation",name="Ways to take part")
        assert ways.get_by_role("link").count()==3
        ways.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
        page.screenshot(path=out/f"{width}-ways.jpg")
        for slug, title in (("read","Read"),("watch","Watch"),("join","Join")):
            link = ways.get_by_role("link",name=title,exact=False)
            link.focus()
            page.keyboard.press("Enter")
            page.wait_for_function("(id)=>location.hash==='#'+id", arg="folio-proposal-"+slug)
            target = page.locator("#folio-proposal-"+slug)
            assert target.evaluate("e=>e===document.activeElement")
            target.locator("img").first.evaluate("async i=>{i.loading='eager';await i.decode()}")
        assert not page.evaluate("document.documentElement.scrollWidth > innerWidth + 2")
        assert page.locator("template[id^=wl-original]").count()==11
        assert not errors, errors
        page.close()
        print(engine,width,"chapter route, collection and proposal destinations pass",flush=True)
