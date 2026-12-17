"""Exercise the Shot 01 guide on a built page or the standalone preview."""
import os
from pathlib import Path
import re
import sys
from playwright.sync_api import expect, sync_playwright

base = sys.argv[1]
engine = os.environ.get('AESOAP_BROWSER', 'chromium')
exe = os.environ.get('AESOAP_BROWSER_EXECUTABLE')
out = Path(os.environ.get('AESOAP_ROOM_SCREENSHOTS', '/tmp/aesoap-director-qa'))
out.mkdir(parents=True, exist_ok=True)
views = [(1440, 900), (768, 950), (390, 844), (320, 760), (844, 390), (2560, 900)]


def framed(page):
    # Source bounds for the reader, pump, bottle base, and candle. SVG and image
    # share a right-aligned cover crop. Check the painted edges, not just the DOM box.
    result = page.locator('#plate').evaluate("""im => {
      const r = im.getBoundingClientRect(), style = getComputedStyle(im);
      const scale = Math.max(r.width / 1672, r.height / 941);
      const x = r.right - 1672*scale, y = r.top + (r.height - 941*scale)/2;
      return {
        source: [im.naturalWidth, im.naturalHeight], fit: style.objectFit,
        transform: style.transform, anchor: style.objectPosition,
        margins: [x + 625*scale - r.left, r.right - x - 1628*scale,
                  y + 250*scale - r.top, r.bottom - y - 817*scale],
        bounds: [r.x, r.y, r.width, r.height]
      };
    }""")
    assert result['source'] == [1672, 941]
    assert result['fit'] == 'cover' and result['anchor'] == '100% 50%', result
    assert result['transform'] == 'none' and min(result['margins']) > 0, result
    assert not page.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
    return result['bounds']


def seek(page, progress):
    page.evaluate("""p => {
      const span = document.querySelector('#journey').offsetHeight -
                   document.querySelector('#stage').offsetHeight;
      window.scrollTo(0, Math.round(p * span));
    }""", progress)
    page.wait_for_function("""p => Math.abs(
        Number(document.querySelector('#stage').dataset.progress) - p) < .003""", arg=progress)


with sync_playwright() as pw, getattr(pw, engine).launch(
        **({'executable_path': exe} if exe else {})) as browser:
    for w, h in views:
        errors, failures = [], []
        page = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='no-preference')
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('response', lambda r: failures.append(r.url) if r.status >= 400 else None)
        page.goto(base)
        page.locator('#plate').evaluate('im => im.decode()')
        expect(page.locator('#guide')).to_be_visible()
        expect(page.locator('html')).to_have_attribute('lang', 'en')
        assert not re.search(r'[\u3400-\u9fff]', page.locator('body').inner_text())
        expect(page.locator('#plate')).to_have_attribute('alt', re.compile('amber Aesoap'))
        before = framed(page)
        start = None
        for step, progress in [('start', 0), ('book', .43), ('neck', .72), ('flower', 1), ('reverse', 0)]:
            seek(page, progress)
            assert all(abs(a - b) < 1.1 for a, b in zip(before, framed(page)))
            transform = page.locator('#butterfly').get_attribute('transform')
            if step == 'start':
                start = transform
            elif step == 'reverse':
                assert transform == start
            else:
                assert transform != start
            if step == 'flower':
                expect(page.locator('#rest')).to_have_attribute('opacity', '1')
            if step == 'neck':
                assert page.locator('#butterfly').evaluate("""el => {
                  const {e, f} = el.transform.baseVal.consolidate().matrix;
                  return e > 1175 && e < 1276 && f > 332 && f < 390;
                }""")
            page.screenshot(path=out / f'{engine}-{w}-{step}.png')
        follow = page.locator('#follow')
        follow.focus()
        for target in [.43, 1, 0]:
            page.keyboard.press('Enter')
            page.wait_for_function("""p => Math.abs(
                Number(document.querySelector('#stage').dataset.progress) - p) < .003""", arg=target)
            page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r())))")
        still = page.get_by_role('button', name='Still view')
        still.click()
        expect(page.locator('#guide')).to_be_hidden()
        expect(follow).to_be_hidden()
        expect(page.locator('#plate')).to_be_visible()
        still.click()
        expect(page.locator('#guide')).to_be_visible()
        follow.focus()
        page.emulate_media(reduced_motion='reduce')
        expect(page.locator('#guide')).to_be_hidden()
        expect(page.locator('#library')).to_be_focused()
        page.reload()
        expect(page.locator('#guide')).to_be_hidden()
        expect(page.locator('#still')).to_be_hidden()
        expect(page.locator('#library')).to_be_visible()
        framed(page)
        assert not errors and not failures, (errors, failures)
        page.close()
        print(engine, w, 'framing, reversible guide, keyboard, and still view passed', flush=True)

    fallback = browser.new_page(viewport={'width': 390, 'height': 844}, java_script_enabled=False)
    fallback.goto(base)
    expect(fallback.locator('#plate')).to_be_visible()
    expect(fallback.locator('#guide')).to_be_hidden()
    expect(fallback.locator('#library')).to_be_visible()
    fallback.close()
