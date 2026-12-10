from pathlib import Path
from html.parser import HTMLParser
import base64, hashlib, json, re
site=Path('site'); p=site/'index.html'; r=site/'release.json'
m=json.loads(r.read_text()); manifest=json.loads(Path('aesoap-release.json').read_text())
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert m['visual_revision']=='281-r6' and m['caption_access_revision']=='r6.1'
assert sha(p)==m['index_sha256']
assert sha(site/m['film'])==m['film_sha256']
assert sha(site/manifest['caption'])==manifest['caption_sha256']
# Recover the original text-free photographic plate from our own approved-direction prototype.
source=Path('prototypes/dynamic-homepage.html').read_text(encoding='utf-8')
class Plate(HTMLParser):
 def __init__(self):super().__init__();self.images=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='img' and a.get('src','').startswith('data:image/webp;base64,'):self.images.append(a['src'])
a=Plate();a.feed(source);assert a.images
raw=base64.b64decode(a.images[0].split(',',1)[1],validate=True)
assert raw[:4]==b'RIFF' and raw[8:12]==b'WEBP' and len(raw)>100000
asset=site/'media/home-reading-plate-r7.webp';asset.write_bytes(raw)
# Reuse the prototype's original photographic butterfly wing sprites, not emoji.
sprites={}
for tag in re.findall(r'<image\b[^>]*>',source):
 cl=re.search(r'class="(bf-near|bf-far)"',tag); url=re.search(r'href="(data:image/webp;base64,[^"]+)"',tag)
 if cl and url:sprites[cl.group(1)]=url.group(1)
assert len(sprites)==2
fragment="""<style id="reference-281-r7-home">
#web-story #art-catalogue .ac-hero{position:relative!important;isolation:isolate;overflow:hidden;display:flex!important;align-items:center!important;justify-content:flex-start!important;height:auto!important;min-height:clamp(580px,calc(100svh - 72px),970px)!important;padding:0!important;background:#211b12!important;color:#f6e9d1!important}
#web-story #art-catalogue .ac-hero .ac-scene{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;aspect-ratio:auto!important;transform:none!important;overflow:hidden;background:#211b12!important;z-index:0!important}
#web-story #art-catalogue .ac-hero .r7-frame{position:absolute;left:50%;top:50%;width:max(100%,calc(clamp(580px,100svh - 72px,970px)*1.7768));aspect-ratio:1672/941;transform:translate(-50%,-50%);pointer-events:none}
#web-story #art-catalogue .ac-hero .r7-frame .ac-concept-scene{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;object-fit:fill!important;max-width:none!important}
#web-story #art-catalogue .ac-hero:before{position:absolute!important;inset:0!important;content:''!important;background:linear-gradient(90deg,#17130d99 0%,#17130d48 32%,transparent 65%),linear-gradient(0deg,#18150f65,transparent 20%)!important;z-index:1!important;pointer-events:none}
#web-story #art-catalogue .ac-hero .ac-copy{position:relative!important;inset:auto!important;transform:none!important;align-self:flex-start;width:62%!important;max-width:850px!important;padding:clamp(72px,13vh,146px) 0 120px 7%!important;z-index:3!important;text-align:left!important}
#web-story #art-catalogue .ac-hero .ac-copy h1{font:italic 400 clamp(48px,5.5vw,94px)/1.02 Georgia,serif!important;letter-spacing:-.045em!important;color:#fff1d8!important;text-shadow:0 2px 25px #1a130c55;margin:0 0 18px!important}
#web-story #art-catalogue .ac-hero .ac-deck{font:italic 400 clamp(18px,1.7vw,27px)/1.45 Georgia,serif!important;color:#f3e4c9!important;margin:0 0 32px!important;max-width:34ch!important}
#web-story #art-catalogue .ac-hero .ac-cta{background:#555b36!important;border:1px solid #a4a27c!important;color:#fff3dc!important;padding:16px 26px!important;min-height:52px!important;font:600 12px/1.4 Arial,sans-serif!important;letter-spacing:.16em!important;box-shadow:none!important}
#web-story #art-catalogue .ac-hero .ac-cta:hover{background:#666f43!important}
#web-story #art-catalogue .ac-hero .ac-rail{position:absolute!important;inset:auto 7% 24px 7%!important;width:auto!important;display:flex!important;flex-wrap:wrap;gap:16px 28px!important;z-index:4!important;max-width:none!important;padding:0!important;align-items:center}
#web-story #art-catalogue .ac-hero .ac-rail a{font:400 14px/1.35 Georgia,serif!important;border:0!important;padding:10px 0!important;min-height:44px!important;color:#f6e9d1!important;background:transparent!important}
#web-story #art-catalogue .ac-hero .ac-rail a:focus-visible,#web-story #art-catalogue .ac-hero .ac-cta:focus-visible{outline:2px solid #f5db9d!important;outline-offset:4px}
#web-story #art-catalogue .ac-hero .ac-butterfly-space,#web-story #art-catalogue .ac-hero .ac-edges,#web-story #art-catalogue .ac-hero .ac-concept-credit{display:none!important}
#web-story #art-catalogue .ac-hero .ac-photo-shadow{display:block;z-index:1;mask-image:radial-gradient(ellipse at 62% 32%,#000 0%,transparent 56%);opacity:.55}
#art-catalogue .r7-optics{position:absolute;inset:0;width:100%;height:100%;overflow:hidden;pointer-events:none}
#art-catalogue .r7-candle{opacity:.7;animation:r7-flicker 4.3s ease-in-out infinite alternate}
#art-catalogue .r7-candle:nth-child(2){animation-delay:-1.8s;animation-duration:3.8s}
#art-catalogue .r7-candle:nth-child(3){animation-delay:-.9s;animation-duration:5.1s}
#art-catalogue .r7-butterfly{animation:r7-flight 20s ease-in-out infinite;transform-box:view-box;transform-origin:0 0}
#art-catalogue .r7-wing{animation:r7-wing .23s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 60%}
#art-catalogue .r7-wing.far{animation-delay:-.11s}
#art-catalogue .ac-hero:not([data-r7-active=true]) :is(.r7-candle,.r7-butterfly,.r7-wing){animation-play-state:paused}
@keyframes r7-flicker{0%,100%{opacity:.58}24%{opacity:.82}53%{opacity:.62}79%{opacity:.91}}
@keyframes r7-wing{0%{transform:scaleX(.38)}100%{transform:scaleX(1)}}
@keyframes r7-flight{0%,100%{transform:translate(1020px,230px) rotate(-12deg)}25%{transform:translate(1085px,174px) rotate(10deg)}52%{transform:translate(1010px,320px) rotate(-8deg)}77%{transform:translate(960px,248px) rotate(-16deg)}}
@media(max-width:1049px){#web-story #art-catalogue .ac-hero{display:flex!important;flex-direction:column!important;min-height:0!important;align-items:stretch!important;justify-content:flex-start!important}
#web-story #art-catalogue .ac-hero .ac-scene{position:relative!important;inset:auto!important;width:100%!important;height:auto!important;aspect-ratio:16/9!important}
#web-story #art-catalogue .ac-hero .r7-frame{width:100%;top:0;left:0;transform:none}
#web-story #art-catalogue .ac-hero:before{display:none!important}
#web-story #art-catalogue .ac-hero .ac-copy{width:100%!important;max-width:none!important;padding:26px 6% 12px!important}
#web-story #art-catalogue .ac-hero .ac-copy h1{font-size:clamp(38px,6.2vw,64px)!important}
#web-story #art-catalogue .ac-hero .ac-rail{position:relative!important;inset:auto!important;padding:4px 6% 18px!important;gap:8px 22px!important}}
@media(prefers-reduced-motion:reduce){#web-story #art-catalogue .ac-hero .ac-photo-shadow,#art-catalogue .r7-optics{display:none!important}}
</style>
<script id="reference-281-r7-home-js">
(()=>{'use strict';function init(){const hero=document.querySelector('#art-catalogue .ac-hero'),scene=hero?.querySelector('.ac-scene'),photo=scene?.querySelector('.ac-concept-scene');if(!hero||!scene||!photo||scene.querySelector('.r7-frame'))return;
const frame=document.createElement('div');frame.className='r7-frame';scene.prepend(frame);frame.append(photo);photo.src='media/home-reading-plate-r7.webp';photo.srcset='';photo.alt='Amber hand wash on natural stone, in a warmly lit botanical reading room';photo.loading='eager';photo.fetchPriority='high';
const shadow=scene.querySelector('.ac-photo-shadow');if(shadow)frame.append(shadow);
frame.insertAdjacentHTML('beforeend', '<svg class="r7-optics" viewBox="0 0 1672 941" aria-hidden="true"><defs><radialGradient id="r7-warm"><stop stop-color="#ffe5a9" stop-opacity=".25"/><stop offset=".45" stop-color="#f8bd6a" stop-opacity=".09"/><stop offset="1" stop-color="#f5b260" stop-opacity="0"/></radialGradient></defs><g style="mix-blend-mode:screen"><ellipse class="r7-candle" cx="280" cy="310" rx="28" ry="35" fill="url(#r7-warm)"/><ellipse class="r7-candle" cx="474" cy="759" rx="39" ry="42" fill="url(#r7-warm)"/><ellipse class="r7-candle" cx="1534" cy="700" rx="72" ry="61" fill="url(#r7-warm)"/></g><g class="r7-butterfly"><image class="r7-wing far" href="__FAR__" width="35" height="28"/><image class="r7-wing near" href="__NEAR__" width="35" height="28"/></g></svg>');
const title=hero.querySelector('.ac-copy h1'),deck=hero.querySelector('.ac-deck');if(title)title.textContent='A Library for Women';if(deck)deck.textContent='Books, rituals and everyday care.';
const mq=matchMedia('(prefers-reduced-motion: reduce)');let visible=false;const sync=()=>hero.dataset.r7Active=String(visible&&!document.hidden&&!mq.matches);if('IntersectionObserver'in window)new IntersectionObserver(e=>{visible=e[0].isIntersecting;sync()}).observe(hero);else{visible=true;sync()}document.addEventListener('visibilitychange',sync);mq.addEventListener?.('change',sync);
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>
""".replace('__FAR__',sprites['bf-far']).replace('__NEAR__',sprites['bf-near'])
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',fragment+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),homepage_revision='281-r7',homepage_plate_sha256=sha(asset));r.write_text(json.dumps(m,indent=2)+'\n')


# R8 candidate: recover the original prototype's functional ritual controls
# and localized window scene, while keeping the already verified R7 page/media.
# The existing Pages workflow runs the full browser gate before deployment.
assert m['homepage_revision']=='281-r7'
assert sha(p)==m['index_sha256']
prototype_svg=re.search(r'<svg class="scene-svg"[\s\S]*?</svg>',source)
assert prototype_svg
svg=prototype_svg.group(0).replace('class="scene-svg"','class="r7-optics r8-scene" aria-hidden="true"',1)
# A flat animated page is not a real filmed performance. Leave the reader intact.
svg=re.sub(r'<g class="page-turn">[\s\S]*?</g>','',svg,count=1)
assert all(x in svg for x in ['id="window-light"','id="candle-sources"','class="water"','class="bf-rest"'])
style="""<style id="reference-281-r8">
#art-catalogue .r8-actions{display:flex;align-items:center;flex-wrap:wrap;gap:8px 18px;margin-top:14px}
#art-catalogue .r8-action,#art-catalogue .r8-bag-trigger{font:500 13px/1.45 Georgia,serif!important;min-height:44px;display:inline-flex;align-items:center;gap:8px;justify-content:center;padding:9px 15px;border:1px solid #bfae886b;background:#282419b3;color:#fff0d5!important;text-decoration:none;cursor:pointer;border-radius:0}
#art-catalogue .r8-action:hover,#art-catalogue .r8-bag-trigger:hover{background:#555b36;color:#fff}
#art-catalogue .r8-action:focus-visible,#art-catalogue .r8-bag-trigger:focus-visible,#r8-bag-dialog button:focus-visible{outline:2px solid #b48a3d;outline-offset:3px}
#art-catalogue .r8-actions .r8-bag-trigger{margin-left:0}
#art-catalogue .r8-scene #daylight-beams{animation:r8-window 19s ease-in-out infinite alternate}
#art-catalogue .r8-scene #daylight-receiver{animation:r8-receiver 19s ease-in-out infinite alternate}
#art-catalogue .r8-scene .local-candle{animation:r8-candle 4.1s ease-in-out infinite alternate}
#art-catalogue .r8-scene .local-candle:nth-child(2){animation-delay:-1.8s;animation-duration:3.8s}
#art-catalogue .r8-scene .local-candle:nth-child(3){animation-delay:-.9s;animation-duration:5.1s}
#art-catalogue .r8-scene .water{stroke-dasharray:7 22;animation:r8-water 3.4s linear infinite;opacity:.36}
#art-catalogue .r8-scene .bf{transform-box:fill-box;transform-origin:center;animation:r8-flight 24s ease-in-out infinite}
#art-catalogue .r8-scene :is(.bf-near,.bf-far){transform-box:fill-box;transform-origin:55% 60%;animation:r8-wing .19s ease-in-out infinite alternate}
#art-catalogue .r8-scene .bf-far{animation-delay:-.085s}
#art-catalogue .r8-scene .bf-flight{animation:r8-flying 24s infinite}
#art-catalogue .r8-scene .bf-rest{opacity:0;animation:r8-rest 24s infinite}
#art-catalogue .ac-hero:not([data-r7-active=true]) .r8-scene *,#art-catalogue .ac-hero[data-r8-paused=true] .r8-scene *,#art-catalogue .ac-hero[data-r8-paused=true] .ac-photo-shadow:before{animation-play-state:paused!important}
@keyframes r8-window{from{opacity:.31;transform:translate(-4px,-2px)}to{opacity:.59;transform:translate(4px,2px)}}
@keyframes r8-receiver{from{opacity:.47}to{opacity:.81}}
@keyframes r8-candle{0%,100%{opacity:.69}24%{opacity:.93}53%{opacity:.76}79%{opacity:.87}}
@keyframes r8-water{to{stroke-dashoffset:-58}}
@keyframes r8-flight{0%,100%{transform:translate(0,0) rotate(-13deg)}13%{transform:translate(130px,-45px) rotate(10deg)}26%{transform:translate(225px,36px) rotate(14deg)}43%{transform:translate(154px,130px) rotate(20deg)}56%,72%{transform:translate(122px,472px) rotate(0deg)}85%{transform:translate(40px,200px) rotate(-17deg)}}
@keyframes r8-wing{from{transform:scaleX(.28) rotate(-3deg)}to{transform:scaleX(1) rotate(4deg)}}
@keyframes r8-flying{0%,55%,74%,100%{opacity:1}57%,72%{opacity:0}}
@keyframes r8-rest{0%,55%,74%,100%{opacity:0}57%,72%{opacity:1}}
#r8-bag-dialog{box-sizing:border-box;color:#352c1e;background:#f1e5cd;border:1px solid #a89675;padding:clamp(20px,5vw,35px);width:min(440px,calc(100% - 32px));max-height:calc(100% - 32px);overflow:auto;box-shadow:0 24px 80px #17130e55;font:16px/1.55 Georgia,serif}
#r8-bag-dialog::backdrop{background:#211b13b8}
#r8-bag-dialog h2{font:400 34px/1.2 Georgia,serif;margin:0 0 20px;color:#352c1e}
#r8-bag-dialog button{cursor:pointer;min-height:44px;min-width:44px;background:transparent;border:1px solid #827354;color:#352c1e;font:inherit;padding:8px 12px}
#r8-bag-dialog .r8-close{float:right;border:none;font-size:24px}
#r8-bag-dialog .r8-bag-row{border-block:1px solid #bba989;padding:16px 0;margin:12px 0}
#r8-bag-dialog .r8-quantity{display:flex;align-items:center;gap:15px;margin-top:12px}
#r8-bag-dialog .r8-note{font:13px/1.6 system-ui,sans-serif}
#r8-bag-dialog [hidden]{display:none!important}
@media(max-width:1049px){#art-catalogue .r8-actions{margin:12px 0 0;gap:8px}#art-catalogue .r8-action,#art-catalogue .r8-bag-trigger{font-size:13px!important;padding:9px 12px}}
@media(prefers-reduced-motion:reduce){#art-catalogue .r8-scene{display:none!important}#art-catalogue .r8-motion-toggle{display:none!important}}
</style>"""
js="""<script id="reference-281-r8-js">
(()=>{'use strict';
const sceneMarkup=__SVG__;
function init(){
 const hero=document.querySelector('#art-catalogue .ac-hero'),frame=hero?.querySelector('.r7-frame'),copy=hero?.querySelector('.ac-copy'),rail=hero?.querySelector('.ac-rail');
 if(!hero||!frame||!copy||!rail||hero.querySelector('.r8-actions'))return;
 const prior=frame.querySelector('.r7-optics');if(!prior)return;
 prior.insertAdjacentHTML('afterend',sceneMarkup);prior.remove();
 // Keep the site's existing primary navigation and film CTA. Reuse section IDs.
 rail.setAttribute('role','navigation');rail.setAttribute('aria-label','Explore the proposal');
 const actions=document.createElement('div');actions.className='r8-actions';
 actions.innerHTML='<a class="r8-action" href="#ac-compare">Explore hand washes →</a><button type="button" class="r8-bag-trigger" aria-haspopup="dialog">Bag <span class="r8-count" aria-live="polite">0</span></button><button type="button" class="r8-action r8-motion-toggle" aria-pressed="false">Pause motion</button>';
 copy.append(actions);
 const craft=document.querySelector('#ac-craft .ac-bandcopy')||document.getElementById('ac-craft');
 if(!craft)throw Error('Missing existing material section');
 const add=document.createElement('button');add.type='button';add.className='r8-action r8-add';add.textContent='Add Aesoap to demo bag';craft.append(add);
 const dlg=document.createElement('dialog');dlg.id='r8-bag-dialog';dlg.setAttribute('aria-labelledby','r8-bag-title');
 dlg.innerHTML='<button type="button" class="r8-close" aria-label="Close bag">×</button><h2 id="r8-bag-title">Your bag</h2><p class="r8-empty">Your bag is empty.</p><div class="r8-bag-row" hidden><strong>Aesoap Hand Wash — concept</strong><div class="r8-quantity"><button type="button" class="r8-minus" aria-label="Decrease quantity">−</button><span class="r8-qty" aria-live="polite">0</span><button type="button" class="r8-plus" aria-label="Increase quantity">+</button></div></div><p class="r8-note">Classroom concept demonstration. No real orders, payments or personal information.</p><button type="button" class="r8-demo" hidden>Complete demo</button><p class="r8-status" role="status"></p>';
 document.body.append(dlg);
 const q=s=>dlg.querySelector(s),open=actions.querySelector('.r8-bag-trigger'),toggle=actions.querySelector('.r8-motion-toggle');let qty=0,previous=null;
 function render(){actions.querySelector('.r8-count').textContent=String(qty);q('.r8-qty').textContent=String(qty);q('.r8-empty').hidden=qty!==0;q('.r8-bag-row').hidden=qty===0;q('.r8-demo').hidden=qty===0}
 function show(){previous=document.activeElement;q('.r8-status').textContent='';render();if(!dlg.open)dlg.showModal()}
 open.addEventListener('click',show);add.addEventListener('click',()=>{qty++;show()});q('.r8-close').addEventListener('click',()=>dlg.close());
 q('.r8-plus').addEventListener('click',()=>{qty++;render()});q('.r8-minus').addEventListener('click',()=>{qty=Math.max(0,qty-1);render();if(!qty)q('.r8-close').focus()});
 q('.r8-demo').addEventListener('click',()=>{q('.r8-status').textContent='Demo complete. No order was placed.'});
 dlg.addEventListener('close',()=>previous?.focus());
 toggle.addEventListener('click',()=>{const paused=hero.dataset.r8Paused!=='true';hero.dataset.r8Paused=String(paused);toggle.setAttribute('aria-pressed',String(paused));toggle.textContent=paused?'Resume motion':'Pause motion'});
 render();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
</script>""".replace('__SVG__',json.dumps(svg,ensure_ascii=True))
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',style+js+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),homepage_revision='281-r8-candidate',homepage_interaction_revision='stage2',homepage_motion_revision='stage3')
r.write_text(json.dumps(m,indent=2)+'\n')
# Add candidate-specific assertions to the existing Chromium release gate
# in the build workspace; the checked-in baseline tests remain unchanged.
qa=Path('scripts/reference-281-r6-qa.py')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   # Stage 2: controls work, are responsive and never submit real orders.
   assert hero.locator('.r8-actions').count()==1
   assert hero.locator('.r8-actions a').get_attribute('href')=='#ac-compare'
   assert page.locator('#ac-compare').count()==1
   hero.locator('.r8-bag-trigger').click()
   dialog=page.locator('#r8-bag-dialog')
   assert dialog.is_visible() and dialog.locator('.r8-empty').is_visible()
   dialog.locator('.r8-close').click()
   page.locator('.r8-add').click()
   assert dialog.is_visible() and dialog.locator('.r8-qty').inner_text()=='1'
   dialog.locator('.r8-plus').click()
   assert dialog.locator('.r8-qty').inner_text()=='2'
   dialog.locator('.r8-minus').click()
   assert dialog.locator('.r8-qty').inner_text()=='1'
   dialog.locator('.r8-demo').click()
   assert 'No order was placed' in dialog.locator('.r8-status').inner_text()
   page.keyboard.press('Escape')
   assert not dialog.is_visible()
   hero.scroll_into_view_if_needed()
   # Stage 3: actual computed animations on the reference-specific layers.
   assert hero.locator('.r8-scene #window-light').count()==1
   assert hero.locator('.r8-scene .bf-rest').count()==1
   water=hero.locator('.r8-scene .water')
   assert water.evaluate("(e)=>getComputedStyle(e).animationName")=='r8-water'
   hero.locator('.r8-motion-toggle').click()
   assert water.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
   hero.locator('.r8-motion-toggle').click()
   assert hero.locator('.r8-motion-toggle').get_attribute('aria-pressed')=='false'
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')
