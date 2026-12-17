"""Verify actual bounded animations, repeated entry and reduced-motion behavior."""
import os
import sys
from playwright.sync_api import sync_playwright

base=sys.argv[1]
engine=os.environ.get("AESOAP_BROWSER","chromium")
exe=os.environ.get("AESOAP_BROWSER_EXECUTABLE")
kwargs={"executable_path":exe} if exe else {}
if exe and engine=="chromium":
    kwargs["args"]=["--no-sandbox","--disable-gpu"]
setup="""(() => {
  window.folioEffects = [];
  const native = Element.prototype.animate;
  Element.prototype.animate = function(keyframes, options) {
    const effect=native.call(this,keyframes,options);
    if (options?.duration === 460 && keyframes?.[0]?.transform === 'translateY(12px)') {
      window.folioEffects.push([this.tagName,this.className,options.delay,options.duration]);
    }
    return effect;
  };
})();"""
route="#art-catalogue .folio-route"
feature="#ac-compare .folio-featured"
campaign="#wl-7 .folio-ways"
hero="#art-catalogue .ac-hero .ac-copy"
def go(page,selector):
    page.locator(selector).evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
with sync_playwright() as pw, getattr(pw,engine).launch(**kwargs) as browser:
    for width,height in [(1440,900),(390,844)]:
        normal=browser.new_page(viewport={"width":width,"height":height},reduced_motion="no-preference")
        normal.add_init_script(setup)
        errors=[]
        normal.on("pageerror",lambda exc: errors.append(str(exc)))
        normal.goto(base,wait_until="domcontentloaded")
        normal.wait_for_function("document.documentElement.dataset.aesoapBoot==='ready'")
        for target,expected in [(hero,3),(route,3),(feature,5),(campaign,3)]:
            go(normal,target)
            normal.wait_for_function("sel=>document.querySelector(sel)?.dataset.folioMotion==='played'",arg=target)
            assert normal.locator(target).is_visible()
        events=normal.evaluate("window.folioEffects")
        assert len(events)==14,events
        assert all(duration==460 and 0<=delay<=220 for _,_,delay,duration in events)
        go(normal,hero);go(normal,campaign)
        normal.wait_for_timeout(550)
        assert normal.evaluate("window.folioEffects.length")==14
        assert not errors, errors
        normal.close()
        reduced=browser.new_page(viewport={"width":width,"height":height},reduced_motion="reduce")
        reduced.add_init_script(setup)
        reduced.goto(base,wait_until="domcontentloaded")
        reduced.wait_for_function("document.documentElement.dataset.aesoapBoot==='ready'")
        for target in (hero,route,feature,campaign):
            go(reduced,target)
            assert reduced.locator(target).is_visible()
        reduced.wait_for_timeout(550)
        assert reduced.evaluate("window.folioEffects.length")==0
        assert reduced.locator(route+" > a > svg").first.evaluate("e=>getComputedStyle(e).transitionDuration")=="0s"
        reduced.close()
        print(engine,width,"14 finite entrances and no reduced-motion effects",flush=True)
