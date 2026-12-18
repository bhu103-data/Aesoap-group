"""Focused rendered checks; call with locally served baseline and candidate URLs."""
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

baseline, candidate = sys.argv[1:3]
output = Path(os.environ.get("AESOAP_SCREENSHOTS", "/tmp/aesoap-editorial-qa"))
output.mkdir(parents=True, exist_ok=True)
engine = os.environ.get("AESOAP_BROWSER", "chromium")
exe = os.environ.get("AESOAP_BROWSER_EXECUTABLE")
settings = {"executable_path": exe} if exe else {}
if engine == "chromium" and exe:
    settings["args"] = ["--no-sandbox", "--disable-gpu", "--no-zygote", "--single-process"]

def inspect(browser_type, url, width, height, label, motion="reduce"):
    with browser_type.launch(**settings) as browser:
        page = browser.new_page(viewport={"width": width, "height": height}, reduced_motion=motion)
        page_errors = []
        broken = []
        page.on("pageerror", lambda error: page_errors.append(str(error)))
        page.on("response", lambda res: broken.append(res.status) if res.status >= 400 and urlparse(res.url).netloc == urlparse(url).netloc else None)
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_function("document.documentElement.dataset.aesoapBoot === 'ready'")
        hero = page.locator("#art-catalogue .ac-hero")
        nav = page.locator("#art-catalogue .r38-chapter-nav")
        nav.wait_for()
        page.locator(".r7-frame .ac-concept-scene").evaluate("img => img.decode()")
        page.evaluate("document.fonts.ready")
        page.screenshot(path=output / f"{label}-{width}-home.jpg")
        nav.evaluate("e => e.scrollIntoView({block:'center',behavior:'instant'})")
        page.screenshot(path=output / f"{label}-{width}-index.jpg")
        links = nav.locator(":scope > a")
        assert links.count() == 7
        link_data = links.evaluate_all("""nodes => nodes.map(el => {
            const r = el.getBoundingClientRect();
            return {href: el.hash, title: [...el.childNodes].filter(
                n => n.nodeType === Node.TEXT_NODE).map(n => n.textContent).join('').trim(),
                size: [r.left,r.right,r.height]};
        })""")
        assert all(left >= -1 and right <= width+1 and height >= 44
                   for left,right,height in [x["size"] for x in link_data]), link_data
        assert not page.evaluate("document.documentElement.scrollWidth > innerWidth + 2")
        snapshot = page.evaluate("""() => ({
          photo: document.querySelector('.r7-frame .ac-concept-scene').getAttribute('src'),
          templates: document.querySelectorAll('template[id^=wl-original]').length,
          film: document.querySelector('#parody video').getAttribute('src') || document.querySelector('#parody video source')?.getAttribute('src'),
          caption: document.querySelector('#parody video track')?.getAttribute('src')
        })""")
        assert snapshot["templates"] == 11
        assert all(snapshot[key] for key in ("photo", "film", "caption")), snapshot
        snapshot = {key: urlparse(value).path.lstrip("/") if isinstance(value, str) else value for key, value in snapshot.items()}
        if label.startswith("after"):
            assert page.locator(".atelier-index-title").text_content() == "Chapter index"
            assert nav.locator(".atelier-index-number").all_text_contents() == [f"{n:02d}" for n in range(1, 8)]
            assert hero.locator("h1").evaluate("el => getComputedStyle(el).fontStyle") == "normal"
            assert nav.evaluate("el => getComputedStyle(el).backgroundColor") == "rgb(250, 249, 246)"
            film = nav.get_by_role("link", name="Film", exact=True)
            film.focus()
            page.keyboard.press("Enter")
            page.wait_for_function("location.hash === '#parody'")
            page.locator("#parody video:visible").first.wait_for()
            link = nav.get_by_role("link", name="Compare", exact=True)
            link.click()
            page.wait_for_function("location.hash === '#compare'")
            bag = page.locator("body > header .r22-global-bag")
            if bag.count() == 0:
                bag = page.locator("body > header [data-aesoap-global-bag]").first
            bag.click()
            dialog = page.locator("#r8-bag-dialog")
            dialog.wait_for()
            page.keyboard.press("Escape")
            dialog.wait_for(state="hidden")
        assert not page_errors, page_errors
        assert not broken, broken
        return snapshot, [(x["href"],x["title"]) for x in link_data]

with sync_playwright() as playwright:
    browser_type = getattr(playwright, engine)
    for width, height in ((1440, 900), (768, 950), (390, 844)):
        before = inspect(browser_type, baseline, width, height, "before")
        after = inspect(browser_type, candidate, width, height, "after")
        assert before == after, (width, before, after)
        print(f"{engine} {width}: media/links parity, layout, and interaction passed", flush=True)
    inspect(browser_type, candidate, 390, 844, "after-motion", motion="no-preference")
    print(f"{engine}: normal-motion mobile smoke passed", flush=True)
