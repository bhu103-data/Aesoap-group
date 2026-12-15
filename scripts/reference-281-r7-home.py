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
// The final quiet-home lifecycle controller owns the hero visibility state.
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
 actions.innerHTML='<a class="r8-action" href="#ac-compare">Explore hand washes →</a><button type="button" class="r8-bag-trigger" aria-haspopup="dialog">Bag <span class="r8-count" aria-live="polite">0</span></button>';
 copy.append(actions);
 const craft=document.querySelector('#ac-craft .ac-bandcopy')||document.getElementById('ac-craft');
 if(!craft)throw Error('Missing existing material section');
 const add=document.createElement('button');add.type='button';add.className='r8-action r8-add';add.textContent='Add Aesoap to demo bag';craft.append(add);
 const dlg=document.createElement('dialog');dlg.id='r8-bag-dialog';dlg.setAttribute('aria-labelledby','r8-bag-title');
 dlg.innerHTML='<button type="button" class="r8-close" aria-label="Close bag">×</button><h2 id="r8-bag-title">Your bag</h2><p class="r8-empty">Your bag is empty.</p><div class="r8-bag-row" hidden><strong>Aesoap Hand Wash — concept</strong><div class="r8-quantity"><button type="button" class="r8-minus" aria-label="Decrease quantity">−</button><span class="r8-qty" aria-live="polite">0</span><button type="button" class="r8-plus" aria-label="Increase quantity">+</button></div></div><p class="r8-note">Classroom concept demonstration. No real orders, payments or personal information.</p><button type="button" class="r8-demo" hidden>Complete demo</button><p class="r8-status" role="status"></p>';
 document.body.append(dlg);
 const q=s=>dlg.querySelector(s),open=actions.querySelector('.r8-bag-trigger');let qty=0,previous=null;
 function render(){actions.querySelector('.r8-count').textContent=String(qty);document.querySelectorAll('[data-aesoap-bag-count]').forEach(e=>e.textContent=String(qty));q('.r8-qty').textContent=String(qty);q('.r8-empty').hidden=qty!==0;q('.r8-bag-row').hidden=qty===0;q('.r8-demo').hidden=qty===0}
 function show(trigger){previous=trigger instanceof HTMLElement?trigger:document.activeElement;q('.r8-status').textContent='';render();if(!dlg.open)dlg.showModal()}
 open.addEventListener('click',()=>show(open));add.addEventListener('click',()=>{qty++;show(add)});document.addEventListener('click',e=>{const t=e.target.closest?.('[data-aesoap-global-bag],[data-aesoap-global-add]');if(!t)return;e.preventDefault();if(t.hasAttribute('data-aesoap-global-add'))qty++;const product=t.closest('#r12-product-dialog');if(product?.open){product.close();show(document.querySelector('.r12-detail-trigger'))}else show(t)});q('.r8-close').addEventListener('click',()=>dlg.close());
 q('.r8-plus').addEventListener('click',()=>{qty++;render()});q('.r8-minus').addEventListener('click',()=>{qty=Math.max(0,qty-1);render();if(!qty)q('.r8-close').focus()});
 q('.r8-demo').addEventListener('click',()=>{q('.r8-status').textContent='Demo complete. No order was placed.'});
 dlg.addEventListener('close',()=>previous?.focus());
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
   assert hero.locator('.r8-motion-toggle').count()==0
   assert hero.locator('.r8-bag-trigger').count()==1
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R9 botanical continuity and butterfly depth correction. R8 already passed
# the release gate. Keep all of its navigation, shopping and media behavior.
import subprocess
assert m['homepage_revision']=='281-r8-candidate'
assert sha(p)==m['index_sha256']
botanical_assets={}
for name,crop in [('blossom','672:248:1000:0'),('foreground','360:360:0:540')]:
 target=site/f'media/r9-{name}.webp'
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(asset),'-vf','crop='+crop,'-frames:v','1','-c:v','libwebp','-quality','86',str(target)],check=True)
 assert 1000<target.stat().st_size<300000
 botanical_assets[name]={'file':target.relative_to(site).as_posix(),'sha256':sha(target)}
assert (site/'media/v240-dapple-shadow.webp').is_file()
rest=re.search(r'<image\b[^>]*class="bf-rest"[^>]*href="(data:image/webp;base64,[^"]+)"',source)
assert rest
# Use one butterfly at the right-hand foreground flower arrangement, not
# a viewport overlay. The whole flight stays to the right of the product.
insect='<g id="r9-insect" class="r9-insect"><g class="r9-flight"><image class="r9-wing r9-far" href="'+sprites['bf-far']+'" x="-108" y="-87" width="216" height="174"/><image class="r9-wing r9-near" href="'+sprites['bf-near']+'" x="-108" y="-87" width="216" height="174"/><ellipse cx="0" cy="0" rx="4.5" ry="19" fill="#51311d" transform="rotate(18)"/></g><image class="r9-rest" href="'+rest.group(1)+'" x="-47" y="-116" width="94" height="125"/></g>'
nature_css="""<style id="reference-281-r9-nature">
#web-story{--r9-ink:#312d22;--r9-paper:#eee1c9;--r9-olive:#4d5637;--r9-forest:#282e20;--r9-stone:#bda88a;--r9-line:#a48f6c;background-color:var(--r9-paper)}
body.delivery-v77.web-first:not(.vdeck-on) header{border-bottom-color:#8c805b}
#web-story #art-catalogue .ac-cta{background-color:#4d5637;border-color:#9a9c73;color:#fff3de!important;box-shadow:none}
#web-story #art-catalogue .ac-cta:is(:hover,:focus-visible){background-color:#5f6944}
#web-story #art-catalogue .ac-band{border-top-color:#9b8967}
#web-story #art-catalogue #ac-craft{background-color:#e5d7bb}
#web-story #art-catalogue #ac-compare{background-color:#e9dcc4}
#web-story #art-catalogue #ac-library{background-color:#282e20;color:#f5e9d0}
#web-story #art-catalogue #ac-library .ac-editorial{background-color:#303727;border-color:#85896b}
#web-story #art-catalogue #ac-finale{background-color:#e6d6b9}
#web-story #compare.compare-consolidated .vd-main.compare{background:linear-gradient(110deg,#eee3ce,#e2d0b2)!important}
#web-story #compare.compare-consolidated .comparison-evidence-r5 a,#web-story #compare.compare-consolidated .return-exhibition-r5{color:#414e30}
#web-story #parody .v279-controls{background:#282e20;border-top-color:#777b5a}
#web-story #parody .v279-controls button:first-child{background:#eadfc6;color:#2e3225}
#web-story #art-catalogue .ac-gallery a{border-color:#8c805f}
#web-story #art-catalogue .ac-feature .ac-plinth{border-top-color:#a9ad7f}
#web-story #art-catalogue .ac-credit{background:#282e20;color:#ede3cd}
#web-story .r9-botanical{display:block!important;position:relative;isolation:isolate;box-sizing:border-box;width:100%;max-width:100%;height:clamp(80px,10vw,155px);margin:0!important;overflow:hidden;pointer-events:none;background:#2d3023;border-block:1px solid #827651;line-height:0}
#web-story .r9-botanical .r9-photo{position:absolute;inset:-5% -2%;width:104%;height:110%;object-fit:cover;object-position:50% 48%;display:block;max-width:none!important;transform-origin:78% 10%;animation:r9-leaf-light 19s ease-in-out infinite alternate;animation-play-state:paused}
#web-story .r9-botanical[data-r9-active=true] .r9-photo{animation-play-state:running}
#web-story .r9-botanical::after{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,#272b20a0,transparent 48%,#272b2030);pointer-events:none}
#web-story .r9-botanical.r9-foreground .r9-photo{object-position:50% 40%;transform-origin:12% 90%;animation-duration:23s}
#web-story .r9-botanical.r9-foreground::after{background:linear-gradient(90deg,#272b2025,transparent 35%,#25291eb3)}
#web-story .r9-botanical.r9-shadows .r9-photo{object-position:center;opacity:.72;animation-duration:27s}
@keyframes r9-leaf-light{from{transform:rotate(-.28deg) translateX(-.3%)}to{transform:rotate(.42deg) translateX(.35%)}}
/* SVG photo-space coordinates: a single foreground insect, approximately
  60–88 plate pixels across in flight. No screen-space parallax or emoji. */
#art-catalogue .r8-scene #r9-insect{filter:drop-shadow(0 1px 1px #2d231c44);transform-origin:0 0;transform-box:view-box;animation:r9-approach 30s infinite;opacity:.94}
#art-catalogue .r8-scene .r9-wing{transform-origin:0 0;transform-box:view-box;animation:r9-wingbeat .24s ease-in-out infinite alternate}
#art-catalogue .r8-scene .r9-far{animation-delay:-.12s;opacity:.91}
#art-catalogue .r8-scene .r9-flight{animation:r9-flight-visible 30s infinite}
#art-catalogue .r8-scene .r9-rest{animation:r9-rest-visible 30s infinite}
@keyframes r9-approach{
0%,100%{transform:translate(1530px,342px) rotate(-18deg) scale(.96)}
12%{transform:translate(1498px,300px) rotate(-24deg) scale(1)}
24%{transform:translate(1418px,268px) rotate(-8deg) scale(.94)}
34%{transform:translate(1440px,211px) rotate(7deg) scale(1)}
42%,71%{transform:translate(1490px,220px) rotate(-12deg) scale(1)}
80%{transform:translate(1460px,275px) rotate(12deg) scale(.99)}
90%{transform:translate(1525px,325px) rotate(23deg) scale(1)}}
@keyframes r9-wingbeat{0%{transform:scaleX(.35) rotate(-6deg)}100%{transform:scaleX(1) rotate(4deg)}}
@keyframes r9-flight-visible{0%,39%,74%,100%{opacity:1}42%,71%{opacity:0}}
@keyframes r9-rest-visible{0%,39%,74%,100%{opacity:0}42%,71%{opacity:1}}
@media(max-width:599px){#web-story .r9-botanical{height:84px}}
@media(prefers-reduced-motion:reduce){#web-story .r9-botanical .r9-photo{animation:none!important;transform:none!important}}
</style>"""
nature_js="""<script id="reference-281-r9-nature-js">
(()=>{'use strict';const insect=__INSECT__;
function init(){
 const root=document.getElementById('web-story'),hero=root?.querySelector('#art-catalogue .ac-hero'),scene=hero?.querySelector('.r8-scene');if(!root||!hero||!scene||root.querySelector('.r9-botanical'))return;
 // Remove prototype flight entirely; keep just one insect inside the existing
 // photographic frame. Preserve the original QA marker for the rest state.
 const old=scene.querySelector('.bf');if(!old)throw Error('Missing original insect');
 const group=old.parentElement;group.insertAdjacentHTML('afterend',insect);group.remove();
 scene.querySelector('.r9-rest').classList.add('bf-rest');
 const plan=[['ac-craft','blossom','media/r9-blossom.webp'],['ac-library','foreground','media/r9-foreground.webp'],['ac-finale','shadows','media/v240-dapple-shadow.webp']];
 const live=[],visible=new Set(),mq=matchMedia('(prefers-reduced-motion: reduce)');
 function sync(){for(const n of live)n.dataset.r9Active=String(visible.has(n)&&!document.hidden&&!mq.matches&&document.documentElement.dataset.aesoapPageActive!=='false')}
 const observer='IntersectionObserver'in window?new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting)visible.add(e.target);else visible.delete(e.target)}sync()},{threshold:.05}):null;
 for(const [id,kind,src] of plan){
 const target=document.getElementById(id);if(!target)throw Error('Missing botanical target '+id);
 const band=document.createElement('div');band.className='r9-botanical r9-'+kind;band.setAttribute('aria-hidden','true');band.dataset.r9For=id;
 const photo=document.createElement('img');photo.className='r9-photo';photo.alt='';photo.src=src;photo.loading='lazy';photo.decoding='async';band.append(photo);
 target.before(band);live.push(band);if(observer)observer.observe(band);else visible.add(band);
 }
 document.addEventListener('visibilitychange',sync);mq.addEventListener?.('change',sync);new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['data-r8-paused']});sync();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
</script>""".replace('__INSECT__',json.dumps(insect,ensure_ascii=True))
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',nature_css+nature_js+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),nature_revision='281-r9-candidate',nature_assets=botanical_assets)
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
extra="""   assert page.locator('.r9-botanical').count()==3
   assert hero.locator('#r9-insect').count()==1
   assert hero.locator('.r8-scene .bf').count()==0
   assert hero.locator('#r9-insect .r9-near').get_attribute('width')=='216'
   assert hero.locator('#r9-insect').evaluate("(e)=>e.ownerSVGElement.classList.contains('r8-scene')")
   for band in page.locator('.r9-botanical').all():
    band.scroll_into_view_if_needed()
    band.locator('img').evaluate("(i)=>i.loading='eager'")
    band.locator('img').evaluate("(i)=>i.decode()")
    assert band.locator('img').evaluate("(i)=>i.naturalWidth>0")
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,extra+anchor)
anchor2="   assert not errors,errors"
assert q.count(anchor2)==1
q=q.replace(anchor2,"   assert page.locator('.r9-botanical img').first.evaluate('(e)=>getComputedStyle(e).animationName')=='none'\n"+anchor2)
qa.write_text(q,encoding='utf-8')


# R10 editorial product presentation candidate (technical revision, not maturity V10).
# Preserve the five original product assets, links, pricing, all motion controls,
# complete film, captions and original templates. No new media or dependencies.
assert m['nature_revision']=='281-r9-candidate'
assert sha(p)==m['index_sha256']
luxury_css="""<style id="reference-281-r10-editorial">
#web-story #art-catalogue #ac-compare{background:#eee4d1!important;padding-block:clamp(24px,4vw,72px)!important}
#web-story #art-catalogue #ac-compare .ac-exhibition{align-items:end;gap:clamp(8px,1.2vw,22px)!important;padding-block:20px 12px!important;min-width:0}
#web-story #art-catalogue #ac-compare .ac-product{border-radius:0!important;padding:8px 4px 0!important;min-width:0;box-shadow:none!important}
#web-story #art-catalogue #ac-compare .ac-pack{height:clamp(115px,11vw,198px)!important;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
#web-story #art-catalogue #ac-compare .ac-pack img{max-width:100%!important;max-height:100%!important;object-fit:contain!important}
#web-story #art-catalogue #ac-compare .ac-feature .ac-pack{height:clamp(150px,14vw,246px)!important}
#web-story #art-catalogue #ac-compare .ac-plinth{min-height:74px!important;padding:12px 5px!important;border:0!important;border-top:1px solid #aa9879!important;border-radius:0!important;background:#e1d4b9!important;color:#383225!important;box-shadow:none!important}
#web-story #art-catalogue #ac-compare .ac-feature .ac-plinth{border-top:2px solid #bcb28e!important;background:#3d4830!important;color:#fff4df!important}
#web-story #art-catalogue #ac-compare .ac-plinth strong{font:500 clamp(13px,1.02vw,17px)/1.3 Georgia,serif!important;white-space:normal!important;overflow-wrap:anywhere}
#web-story #art-catalogue #ac-compare .ac-plinth small{font:400 11px/1.45 system-ui,sans-serif!important;white-space:normal!important;overflow-wrap:anywhere}
#web-story #art-catalogue #ac-compare .ac-product:focus-visible{outline:2px solid #566143!important;outline-offset:4px}
#web-story #art-catalogue #ac-compare .ac-feature .ac-plinth :is(strong,small,.ac-price){color:inherit!important}
#web-story #art-catalogue :is(#ac-craft,#ac-compare,#ac-finale) .ac-bandcopy h2{font-weight:400!important;font-size:clamp(27px,2.6vw,43px)!important;line-height:1.12!important;letter-spacing:-.025em!important}
#web-story #art-catalogue .r9-botanical .r9-photo{transform:none!important;animation:none!important}
/* A crop is a stationary editorial photograph, not moving foliage. Real
   scene-layer animation remains in the existing homepage SVG. */
@media(max-width:599px){
#web-story #art-catalogue #ac-compare .ac-pack{height:clamp(112px,29vw,168px)!important}
#web-story #art-catalogue #ac-compare .ac-feature .ac-pack{height:clamp(148px,37vw,205px)!important}
#web-story #art-catalogue #ac-compare .ac-plinth{min-height:66px!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',luxury_css+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),editorial_revision='281-r10-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
editorial_checks="""   exhibition=page.locator('#ac-compare .ac-exhibition')
   assert exhibition.locator('.ac-product').count()==5
   assert exhibition.locator('.ac-feature').count()==1
   exhibition.scroll_into_view_if_needed()
   sizes=exhibition.locator('.ac-product').evaluate_all("(cards)=>cards.map(c=>({featured:c.classList.contains('ac-feature'),h:c.querySelector('.ac-pack').getBoundingClientRect().height,w:c.getBoundingClientRect().width}))")
   assert all(x['w']>0 and x['h']>=110 for x in sizes),sizes
   assert max(x['h'] for x in sizes if x['featured'])>max(x['h'] for x in sizes if not x['featured']),sizes
   assert exhibition.locator('.ac-feature .ac-plinth').evaluate("(e)=>getComputedStyle(e).backgroundColor")=='rgb(61, 72, 48)'
   assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2")
   exhibition.screenshot(path=f'qa-r10-{w}-product-exhibition.png')
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,editorial_checks+anchor)
qa.write_text(q,encoding='utf-8')



# Visible rockery and butterfly correction. The original plate contains a
# shallow moss bowl at x=907..1118. Keep the larger landscape on that bowl,
# not over the product label, and retain it when motion is disabled.
assert m['editorial_revision']=='281-r10-candidate'
assert sha(p)==m['index_sha256']
rock=re.search(r'<g aria-hidden="true"><ellipse cx="1010"[\s\S]*?</g>',svg)
assert rock and 'clip-path="url(#rock-shape)"' in rock.group(0)
rock_body=rock.group(0)
water=re.search(r'<path class="water"[^>]*/>',rock_body)
assert water
rock_body=rock_body.replace(water.group(0),'')
defs=[]
for name,tag in [('rock-shape','clipPath'),('rock-light','linearGradient'),('contact','filter')]:
 pattern=r'<'+tag+r'\b[^>]*id="'+name+r'"[\s\S]*?</'+tag+r'>'
 match=re.search(pattern,svg)
 assert match,name
 defs.append(match.group(0))
rock_svg='<svg class="r11-landscape" viewBox="0 0 1672 941" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><defs>'+''.join(defs)+'</defs><g class="r11-rockery" transform="translate(1010 742) scale(2.12) translate(-1010 -742)">'+rock_body+'</g></svg>'
for name in ['rock-shape','rock-light','contact']:
 rock_svg=rock_svg.replace('id="'+name+'"','id="r11-'+name+'"').replace('url(#'+name+')','url(#r11-'+name+')')
landscape="""<style id="reference-r11-landscape">
#art-catalogue .r7-frame .r11-landscape{position:absolute;inset:0;width:100%;height:100%;overflow:hidden;pointer-events:none;display:block}
#art-catalogue .r8-scene .r11-stream .water{stroke-width:1.35;stroke-linecap:round;opacity:.73;stroke-dasharray:4 13;animation-duration:2.2s}
#art-catalogue .r8-scene .r11-stream .r11-water-bed{fill:none;stroke:#fff1cd;stroke-width:1.2;opacity:.24}
#art-catalogue .r8-scene .r11-stream .r11-pool{fill:none;stroke:#eddfbb;stroke-width:.8;opacity:.34;transform-box:fill-box;transform-origin:center;animation:r11-pool 2.2s ease-out infinite}
@keyframes r11-pool{0%{transform:scale(.6);opacity:.38}100%{transform:scale(1.18);opacity:0}}
</style>
<script id="reference-r11-landscape-js">
(()=>{'use strict';function init(){
const frame=document.querySelector('#art-catalogue .r7-frame'),scene=frame?.querySelector('.r8-scene');if(!scene||frame.querySelector('.r11-landscape'))return;
const water=scene.querySelector('.water');if(!water)throw Error('Missing original waterfall');
const old=water.parentElement;
const stream=document.createElementNS('http://www.w3.org/2000/svg','g');stream.setAttribute('class','r11-stream');stream.setAttribute('transform','translate(1010 742) scale(2.12) translate(-1010 -742)');
const bed=water.cloneNode(false);bed.setAttribute('class','r11-water-bed');stream.append(bed,water);
const pool=document.createElementNS('http://www.w3.org/2000/svg','ellipse');pool.setAttribute('class','r11-pool');pool.setAttribute('cx','1025');pool.setAttribute('cy','739');pool.setAttribute('rx','7');pool.setAttribute('ry','1.6');stream.append(pool);
old.replaceWith(stream);
scene.insertAdjacentHTML('beforebegin',__ROCK__);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>""".replace('__ROCK__',json.dumps(rock_svg,ensure_ascii=True))
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',landscape+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),landscape_revision='r11-visible-rockery-butterfly-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   rock=hero.locator('.r11-landscape .r11-rockery')
   assert rock.count()==1 and rock.is_visible()
   dims=rock.evaluate("(e)=>({w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height})")
   assert dims['w']>=w*.10 and dims['h']>=w*.045,dims
   assert hero.locator('.r8-scene .r11-stream .water').count()==1
   assert hero.locator('#r9-insect .r9-rest').get_attribute('width')=='94'
   page.screenshot(path=f'qa-r11-{w}-visible-landscape.png')
"""
q=q.replace(anchor,checks+anchor)
anchor2="   assert not errors,errors"
assert q.count(anchor2)==1
q=q.replace(anchor2,"   assert hero.locator('.r11-landscape').evaluate('(e)=>getComputedStyle(e).display')!='none'\n"+anchor2)
qa.write_text(q,encoding='utf-8')

# Fix obsolete R1 entry redirects at the final assembly step, after all legacy
# transforms. Preserve tracking parameters and non-legacy section anchors.
s=p.read_text(encoding='utf-8')
legacy="location.pathname+'?release=281-r1#ac-home'"
# The first legacy script may use an escaped literal in the Python source,
# but its emitted HTML contains this exact expression.
assert s.count(legacy)==2, 'Expected exactly two legacy entry redirects'
revision='281-opening-motion-20261215-v2'
replacement="(()=>{const u=new URL(location.href);u.searchParams.set('release','"+revision+"');u.hash='ac-home';return u.pathname+u.search+u.hash})()"
s=s.replace(legacy,replacement)
# Mark the assembled revision without adding another user-visible heading.
assert s.count('</head>')==1
s=s.replace('</head>','<meta name="aesoap-home-revision" content="'+revision+'"></head>')
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),entry_revision=revision)
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.wait_for_selector('#art-catalogue .ac-photo-shadow',state='attached')"
assert q.count(anchor)==1
q=q.replace("page.goto(base+'?release=281-r6#intro'", "page.goto(base+'?release=281-r1&utm_source=qa#intro'")
q=q.replace(anchor,anchor+"\n   page.wait_for_function(\"()=>location.hash==='#ac-home'&&new URLSearchParams(location.search).get('release')==='"+revision+"'\")\n   assert page.evaluate(\"()=>new URLSearchParams(location.search).get('utm_source')\")=='qa'\n   assert page.locator('meta[name=aesoap-home-revision]').get_attribute('content')=='"+revision+"'")
qa.write_text(q,encoding='utf-8')


# R12: an independent, accessible concept-product detail experience.
# Reuse the original exhibition image; no duplicate product row or invented
# claims. All existing comparison and demo shopping controls remain intact.
assert sha(p)==m['index_sha256']
assert m['editorial_revision']=='281-r10-candidate'
detail="""<style id="reference-281-r12-product">
#web-story #art-catalogue .r12-detail-trigger{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 16px;margin:8px 10px 0 0;background:#414b34;color:#fff4df;border:1px solid #414b34;font:400 14px/1.4 Georgia,serif;cursor:pointer}
#web-story #art-catalogue .r12-detail-trigger:hover{background:#535e44}
#web-story #art-catalogue .r12-detail-trigger:focus-visible,#r12-product-dialog button:focus-visible{outline:2px solid #9d763e;outline-offset:4px}
#r12-product-dialog{box-sizing:border-box;width:min(860px,calc(100% - 28px));max-height:calc(100% - 32px);overflow:auto;padding:0;border:1px solid #9b8967;border-radius:0;background:#f0e7d4;color:#342e23;box-shadow:0 24px 70px #211a1455}
#r12-product-dialog::backdrop{background:#1e211bcc}
#r12-product-dialog .r12-close{position:absolute;right:10px;top:10px;z-index:2;min-width:44px;min-height:44px;border:1px solid #9b8967;background:#f0e7d4;color:#342e23;font:24px/1 Georgia,serif;cursor:pointer}
#r12-product-dialog .r12-grid{display:grid;grid-template-columns:1fr 1fr;min-width:0}
#r12-product-dialog .r12-photo{display:grid;place-items:center;min-width:0;min-height:320px;padding:30px;background:radial-gradient(ellipse at 50% 35%,#eee2c8,#c4af8b)}
#r12-product-dialog .r12-photo img{display:block;width:100%;height:clamp(200px,29vw,410px);object-fit:contain;max-width:100%}
#r12-product-dialog .r12-copy{padding:clamp(28px,5vw,58px);align-self:center;min-width:0}
#r12-product-dialog h2{font:400 clamp(30px,4vw,48px)/1.08 Georgia,serif;letter-spacing:-.025em;margin:0 0 18px;color:#342e23}
#r12-product-dialog p{font:400 15px/1.7 system-ui,sans-serif;margin:0 0 18px;color:#494333}
#r12-product-dialog .r12-note{font-size:12px;border-top:1px solid #bca98b;padding-top:16px}
#r12-product-dialog .r12-done{min-height:44px;padding:10px 18px;color:#fff4df;background:#414b34;border:1px solid #414b34;font:400 14px/1.4 Georgia,serif;cursor:pointer}
@media(max-width:599px){#r12-product-dialog .r12-grid{grid-template-columns:1fr}#r12-product-dialog .r12-photo{min-height:0;padding:20px}#r12-product-dialog .r12-copy{padding:24px}}
</style>
<script id="reference-281-r12-product-js">
(()=>{'use strict';function init(){
const root=document.getElementById('art-catalogue'),feature=root?.querySelector('#ac-compare .ac-feature'),add=root?.querySelector('.r8-add'),image=feature?.querySelector('.ac-pack img');
if(!root||!feature||!add||!image||document.getElementById('r12-product-dialog'))return;
const trigger=document.createElement('button');trigger.type='button';trigger.className='r12-detail-trigger';trigger.textContent='Discover Aesoap';trigger.setAttribute('aria-haspopup','dialog');add.before(trigger);
const dlg=document.createElement('dialog');dlg.id='r12-product-dialog';dlg.setAttribute('aria-labelledby','r12-title');
dlg.innerHTML='<button class="r12-close" type="button" aria-label="Close product details">×</button><div class="r12-grid"><div class="r12-photo"></div><div class="r12-copy"><h2 id="r12-title">Aesoap Hand Wash</h2><p>A hand-care concept inspired by the quiet rhythm of everyday rituals, natural materials and considered design.</p><p class="r12-note">Classroom concept product. The image is a design representation, not proof of availability, ingredients or performance.</p><button class="r12-done" type="button">Return to the ritual</button></div></div>';
const photo=document.createElement('img');photo.alt=image.alt||'Aesoap concept hand wash';photo.decoding='async';dlg.querySelector('.r12-photo').append(photo);document.body.append(dlg);
trigger.addEventListener('click',()=>{photo.src=image.currentSrc||image.src;dlg.showModal()});
for(const b of dlg.querySelectorAll('button'))b.addEventListener('click',()=>dlg.close());
dlg.addEventListener('close',()=>trigger.focus());
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',detail+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),product_detail_revision='281-r12-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   detail_trigger=page.locator('.r12-detail-trigger')
   assert detail_trigger.count()==1
   detail_trigger.click()
   detail=page.locator('#r12-product-dialog')
   assert detail.is_visible()
   assert detail.locator('h2').inner_text()=='Aesoap Hand Wash'
   detail.locator('img').evaluate('(i)=>i.decode()')
   assert detail.locator('img').evaluate('(i)=>i.naturalWidth>0')
   assert detail.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2')
   page.screenshot(path=f'qa-r6-{w}-r12-product-detail.png')
   page.keyboard.press('Escape')
   assert not detail.is_visible()
   assert detail_trigger.evaluate('(e)=>document.activeElement===e')
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Living botanical scene: correct actual on-screen insect size, animate
# independent optical layers and add local foliage shadows to every chapter.
assert m['entry_revision']==revision and m['product_detail_revision']=='281-r12-candidate' and sha(p)==m['index_sha256']
assert (site/'media/v240-dapple-shadow.webp').is_file()
living = r"""<style id="r11-living-scenes">
#art-catalogue .r8-scene{--living-butterfly-scale:1.0}
#art-catalogue .r8-scene #r9-insect{animation:r11-flight-path 18s linear infinite;filter:drop-shadow(0 1px 1.5px #37291745)}
#art-catalogue .r8-scene #r9-insect .r9-wing{animation:r11-wingbeat .16s linear infinite}
#art-catalogue .r8-scene #r9-insect .r9-far{animation-delay:-.008s}
#art-catalogue .r8-scene #r9-insect .r9-flight{animation:r11-flight-visible 18s linear infinite}
#art-catalogue .r8-scene #r9-insect .r9-rest{animation:r11-rest-visible 18s linear infinite}
@keyframes r11-flight-path{
0%{transform:translate(1500.00px,123.00px) rotate(-16.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
2%{transform:translate(1489.12px,119.84px) rotate(-18.93deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
4%{transform:translate(1471.56px,113.52px) rotate(-20.94deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
6%{transform:translate(1450.44px,106.08px) rotate(-22.10deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
8%{transform:translate(1428.88px,99.56px) rotate(-22.43deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
10%{transform:translate(1410.00px,96.00px) rotate(-22.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
12%{transform:translate(1391.93px,95.86px) rotate(-20.61deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
14%{transform:translate(1372.58px,97.79px) rotate(-18.22deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
16%{transform:translate(1354.78px,101.09px) rotate(-15.14deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
18%{transform:translate(1341.31px,105.06px) rotate(-11.63deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
20%{transform:translate(1335.00px,109.00px) rotate(-8.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
22%{transform:translate(1337.96px,113.49px) rotate(-3.63deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
24%{transform:translate(1348.31px,118.98px) rotate(1.68deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
26%{transform:translate(1362.89px,124.63px) rotate(7.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
28%{transform:translate(1378.51px,129.58px) rotate(11.42deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
30%{transform:translate(1392.00px,133.00px) rotate(14.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
32%{transform:translate(1403.89px,134.29px) rotate(14.79deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
34%{transform:translate(1416.40px,134.02px) rotate(14.55deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
36%{transform:translate(1428.90px,133.07px) rotate(13.47deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
38%{transform:translate(1440.75px,132.33px) rotate(11.73deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
40%{transform:translate(1451.33px,132.68px) rotate(9.51deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
42%{transform:translate(1460.00px,135.00px) rotate(7.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
44%{transform:translate(1465.31px,142.34px) rotate(2.57deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
46%{transform:translate(1467.25px,153.80px) rotate(-3.80deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
48%{transform:translate(1467.31px,164.36px) rotate(-9.52deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
50%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
52%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
54%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
56%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
58%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
60%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
62%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
64%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
66%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
68%{transform:translate(1467.00px,169.00px) rotate(-12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
70%{transform:translate(1463.24px,163.79px) rotate(-13.18deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
72%{transform:translate(1454.33px,151.02px) rotate(-15.86deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
74%{transform:translate(1443.80px,134.96px) rotate(-18.75deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
76%{transform:translate(1435.17px,119.86px) rotate(-20.56deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
78%{transform:translate(1432.00px,110.00px) rotate(-20.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
80%{transform:translate(1434.83px,105.43px) rotate(-16.16deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
82%{transform:translate(1441.05px,103.01px) rotate(-9.93deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
84%{transform:translate(1449.41px,102.25px) rotate(-2.64deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
86%{transform:translate(1458.68px,102.66px) rotate(4.35deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
88%{transform:translate(1467.62px,103.74px) rotate(9.68deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
90%{transform:translate(1475.00px,105.00px) rotate(12.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
92%{transform:translate(1482.60px,107.77px) rotate(9.86deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
94%{transform:translate(1491.37px,112.62px) rotate(4.04deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
96%{transform:translate(1498.85px,117.88px) rotate(-3.52deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
98%{transform:translate(1502.55px,121.89px) rotate(-10.85deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}
100%{transform:translate(1500.00px,123.00px) rotate(-16.00deg) scale(var(--living-butterfly-scale));animation-timing-function:linear}}
@keyframes r11-wingbeat{0%,100%{transform:scaleX(1) rotate(4deg)}22%{transform:scaleX(.67) rotate(-1deg)}43%{transform:scaleX(.46) rotate(-5deg)}68%{transform:scaleX(.73) rotate(1deg)}88%{transform:scaleX(.96) rotate(4deg)}}
@keyframes r11-flight-visible{0%,47%,71%,100%{opacity:1}50%,68%{opacity:0}}
@keyframes r11-rest-visible{0%,47%,71%,100%{opacity:0}50%,68%{opacity:1}}
#art-catalogue .r8-scene #daylight-beams{animation:r11-daylight 9s ease-in-out infinite alternate}
#art-catalogue .r8-scene #daylight-receiver{animation:r11-receiver 9s ease-in-out infinite alternate}
@keyframes r11-daylight{from{opacity:.35;transform:translate(-9px,-3px)}to{opacity:.83;transform:translate(10px,4px)}}
@keyframes r11-receiver{from{opacity:.40}to{opacity:.91}}
#art-catalogue .r8-scene .local-candle>ellipse:last-child{transform-box:fill-box;transform-origin:50% 95%;animation:r11-flame 1.8s ease-in-out infinite alternate}
#art-catalogue .r8-scene .local-candle:nth-child(2)>ellipse:last-child{animation-duration:2.3s;animation-delay:-.6s}
#art-catalogue .r8-scene .local-candle:nth-child(3)>ellipse:last-child{animation-duration:1.4s;animation-delay:-.3s}
@keyframes r11-flame{0%,100%{transform:scale(.88,.95) rotate(-3deg);opacity:.78}45%{transform:scale(1.12,1.14) rotate(4deg);opacity:1}75%{transform:scale(.94,.9) rotate(-1deg);opacity:.86}}
#art-catalogue .r8-scene .water{stroke-width:1.6;stroke-dasharray:5 8;opacity:.70;animation:r11-flow 1.45s linear infinite}
#art-catalogue .r8-scene .r11-water-glint{fill:none;stroke:#ffedbd;stroke-width:1.2;stroke-linecap:round;stroke-dasharray:3 10;opacity:.65;animation:r11-flow 1.8s linear infinite}
@keyframes r11-flow{to{stroke-dashoffset:-26}}
#web-story .r11-positioned{position:relative}
#web-story .r11-living-chapter>.r11-leaf-shadow{position:absolute;inset:0 0 auto auto;width:clamp(100px,32%,430px);height:clamp(82px,18vw,225px);overflow:hidden;pointer-events:none;z-index:2;opacity:.26;mix-blend-mode:multiply;mask-image:radial-gradient(ellipse at 92% 4%,#000 6%,#000a 40%,transparent 76%)}
#web-story .r11-leaf-shadow:before{content:'';position:absolute;inset:-15%;background:url('media/v240-dapple-shadow.webp') center/cover no-repeat;animation:r11-leaf-shade 12s ease-in-out infinite alternate;animation-play-state:paused;transform-origin:90% 0}
#web-story .r11-living-chapter[data-r11-active=true]>.r11-leaf-shadow:before{animation-play-state:running}
#web-story .r11-living-chapter.r11-library>.r11-leaf-shadow{opacity:.20;mix-blend-mode:screen}
#web-story .r11-living-chapter.r11-film>.r11-leaf-shadow{opacity:.10;height:80px}
@keyframes r11-leaf-shade{from{transform:translate(-4%,1%) rotate(-1.6deg);opacity:.66}to{transform:translate(4%,-1%) rotate(1.6deg);opacity:1}}
@media(max-width:1049px){#art-catalogue .r8-scene{--living-butterfly-scale:1.12}}
@media(max-width:599px){#art-catalogue .r8-scene{--living-butterfly-scale:1.28}#web-story .r11-living-chapter>.r11-leaf-shadow{width:42%;height:86px;opacity:.19}}
@media(prefers-reduced-motion:reduce){#web-story .r11-leaf-shadow:before{animation:none!important;transform:none!important}}
</style><script id="r11-living-scenes-js">
(()=>{'use strict';
function init(){
 const root=document.getElementById('web-story'),hero=root?.querySelector('#art-catalogue .ac-hero'),scene=hero?.querySelector('.r8-scene');if(!root||!hero||!scene||root.querySelector('.r11-leaf-shadow'))return;
 const water=scene.querySelector('.water');if(water){const glint=water.cloneNode(false);glint.setAttribute('class','r11-water-glint');glint.setAttribute('transform','translate(1.4 0)');water.after(glint)}
 const ids=['site-opening','intro','compare','retail','parody','value','reviews','audience','ac-craft','ac-compare','ac-library','ac-finale',...Array.from({length:11},(_,i)=>'wl-'+(i+1))];
 const chapters=ids.map(id=>document.getElementById(id)).filter(Boolean),visible=new Set(),mq=matchMedia('(prefers-reduced-motion: reduce)');
 const sync=()=>chapters.forEach(e=>e.dataset.r11Active=String(visible.has(e)&&!document.hidden&&!mq.matches&&document.documentElement.dataset.aesoapPageActive!=='false'));
 const observer='IntersectionObserver'in window?new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting)visible.add(e.target);else visible.delete(e.target)}sync()},{threshold:0}):null;
 for(const e of chapters){
  e.classList.add('r11-living-chapter');if(getComputedStyle(e).position==='static')e.classList.add('r11-positioned');
  if(e.id.startsWith('wl-')||e.id==='ac-library')e.classList.add('r11-library');if(e.id==='parody')e.classList.add('r11-film');
  const shade=document.createElement('span');shade.className='r11-leaf-shadow';shade.setAttribute('aria-hidden','true');e.append(shade);if(observer)observer.observe(e);else visible.add(e);
 }
 document.addEventListener('visibilitychange',sync);mq.addEventListener?.('change',sync);new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['data-r8-paused']});sync();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',living+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),living_revision='281-r20-flower-contact-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
# Existing R8 animation-name test must follow the new independent water animation.
assert q.count("=='r8-water'")==1
q=q.replace("=='r8-water'","=='r11-flow'")
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   # Measure real changes in photo-space, not only presence of animation CSS.
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   insect=hero.locator('#r9-insect')
   assert insect.evaluate("(e)=>getComputedStyle(e).animationName")=='r11-flight-path'
   insect.evaluate("(e)=>{e.getAnimations()[0].currentTime=800}")
   wing=hero.locator('#r9-insect .r9-near')
   wing.evaluate("(e)=>{e.getAnimations()[0].currentTime=180}")
   first=insect.evaluate("(e)=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}}")
   page.screenshot(path=f'qa-r11-{w}-motion-a.png')
   page.wait_for_timeout(850)
   second=insect.evaluate("(e)=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}}")
   assert first['w']>=max(27,w*.035),first
   assert abs(first['x']-second['x'])+abs(first['y']-second['y'])>4,(first,second)
   water=hero.locator('.r8-scene .water')
   a=water.evaluate("(e)=>getComputedStyle(e).strokeDashoffset")
   page.wait_for_timeout(350)
   b=water.evaluate("(e)=>getComputedStyle(e).strokeDashoffset")
   assert a!=b,(a,b)
   page.screenshot(path=f'qa-r11-{w}-motion-b.png')
   assert hero.locator('.r11-water-glint').count()==1
   chapter_count=page.evaluate("()=>['site-opening','intro','compare','retail','parody','value','reviews','audience','ac-craft','ac-compare','ac-library','ac-finale',...Array.from({length:11},(_,i)=>'wl-'+(i+1))].filter(id=>document.getElementById(id)).length")
   assert chapter_count>=19
   assert page.locator('.r11-living-chapter > .r11-leaf-shadow').count()==chapter_count
   for cid in ['intro','retail','value','wl-11']:
    chapter=page.locator('#'+cid)
    chapter.scroll_into_view_if_needed()
    page.wait_for_function("(id)=>document.getElementById(id).dataset.r11Active==='true'",arg=cid)
    leaf=chapter.locator('.r11-leaf-shadow')
    before=leaf.evaluate("(e)=>getComputedStyle(e,'::before').transform")
    page.wait_for_timeout(400)
    after=leaf.evaluate("(e)=>getComputedStyle(e,'::before').transform")
    assert before!=after,(cid,before,after)
   hero.scroll_into_view_if_needed()
   print('R11 observed movement:',w,first,second,'chapters:',chapter_count,flush=True)
"""
q=q.replace(anchor,checks+anchor)
reduced="   assert not errors,errors"
assert q.count(reduced)==1
q=q.replace(reduced,"   assert page.locator('#intro > .r11-leaf-shadow').evaluate(\"(e)=>getComputedStyle(e,'::before').animationName\")=='none'\n"+reduced)
qa.write_text(q,encoding='utf-8')


# R13: give material details and library their own spacious editorial compositions.
# Reuse existing media and content rather than introducing repetitive decorations.
assert sha(p)==m['index_sha256']
assert m['product_detail_revision']=='281-r12-candidate'
editorial="""<style id="reference-281-r13-editorial">
#web-story #art-catalogue #ac-craft{padding-block:clamp(24px,4vw,68px)!important;min-height:0!important;align-items:center!important}
#web-story #art-catalogue #ac-craft .ac-gallery{min-width:0;gap:clamp(8px,1.15vw,20px)!important}
#web-story #art-catalogue #ac-craft .ac-gallery a{height:clamp(175px,18vw,310px)!important;min-width:0;border-radius:0!important;box-shadow:none!important;border-color:#b5a181!important}
#web-story #art-catalogue #ac-craft .ac-gallery img{object-fit:cover!important;max-width:100%;filter:none!important}
#web-story #art-catalogue #ac-craft .ac-gallery span:not(.ac-cinema-light){font-size:clamp(11px,1vw,15px)!important;line-height:1.45!important;padding-bottom:12px!important}
#web-story #art-catalogue #ac-craft .ac-notes{gap:14px!important;line-height:1.55!important}
#web-story #art-catalogue #ac-library{min-height:0!important;padding-block:clamp(26px,4.5vw,76px)!important;isolation:isolate;align-items:center!important}
#web-story #art-catalogue #ac-library h2{font-size:clamp(29px,3.2vw,52px)!important;line-height:1.12!important;letter-spacing:-.025em!important;color:#f5e7cc!important}
#web-story #art-catalogue #ac-library .ac-editorial{position:relative;min-width:0;min-height:0!important;padding:clamp(12px,1.8vw,24px)!important;background:#303727!important;border:1px solid #7e8265!important;box-shadow:none!important;border-radius:0!important}
#web-story #art-catalogue #ac-library .ac-editorial img{width:100%;max-width:100%;max-height:320px!important;object-fit:cover;object-position:center}
#web-story #art-catalogue #ac-library .ac-editorial p{line-height:1.65!important;color:#f0e5ce!important}
#web-story #art-catalogue #ac-library .ac-library-set{opacity:.72}
#web-story #art-catalogue :is(#ac-library,#ac-craft) a:focus-visible{outline:2px solid #c8a56a!important;outline-offset:3px}
@media(min-width:1050px){
#web-story #art-catalogue #ac-library .ac-editorial{align-self:stretch}
#web-story #art-catalogue #ac-library .ac-library-set{inset:0 29% 0 20%!important}
}
@media(max-width:599px){
#web-story #art-catalogue #ac-craft .ac-gallery a{height:clamp(145px,48vw,250px)!important}
#web-story #art-catalogue #ac-library .ac-editorial{padding:16px!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',editorial+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),library_material_revision='281-r15-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   for selector,label in [('#ac-craft','material'),('#ac-library','library')]:
    chapter=page.locator(selector)
    assert chapter.count()==1 and chapter.is_visible(),label
    chapter.scroll_into_view_if_needed()
    assert chapter.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2'),label
    assert chapter.locator('h2').first.is_visible(),label
    chapter.screenshot(path=f'qa-r6-{w}-r15-{label}.png')
   cards=page.locator('#ac-craft .ac-gallery a')
   assert cards.count()>=3
   assert all(x>=140 for x in cards.evaluate_all('(nodes)=>nodes.map(e=>e.getBoundingClientRect().height)'))
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R16: fix actual 390px screenshot defect: the horizontally scrolling header
# concealed the final campaign/conclusion links. Use a two-row compact nav
# with all seven existing links visible and adequate touch targets.
assert m['library_material_revision']=='281-r15-candidate' and sha(p)==m['index_sha256']
navfix="""<style id="reference-281-r16-navigation">
@media(max-width:599px){
body.delivery-v77.web-first:not(.vdeck-on)>header{box-sizing:border-box;display:flex!important;flex-wrap:wrap!important;align-items:center!important;justify-content:space-between!important;padding:7px 14px 5px!important;gap:2px!important;height:auto!important;min-height:0!important;background:#28251c!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>nav{box-sizing:border-box;display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr));width:100%!important;flex:1 1 100%!important;gap:0 4px!important;overflow:visible!important;padding:0!important;align-items:stretch;justify-content:stretch!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>nav>a{display:flex!important;align-items:center;justify-content:center;min-height:44px!important;min-width:0;padding:5px 2px!important;white-space:normal!important;text-align:center;font:500 10px/1.25 system-ui,sans-serif!important;letter-spacing:.025em!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>nav>a:focus-visible{outline-offset:-3px!important}
html:has(body.delivery-v77.web-first:not(.vdeck-on)){scroll-padding-top:144px}
}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',navfix+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),navigation_revision='281-r16-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   if w==390:
    nav=page.locator('body > header nav')
    assert nav.locator('a').count()==7
    bounds=nav.locator('a').evaluate_all("(links)=>links.map(e=>{const r=e.getBoundingClientRect();return {left:r.left,right:r.right,h:r.height,text:e.textContent}})")
    assert all(x['left']>=0 and x['right']<=w+1 and x['h']>=44 for x in bounds),bounds
    assert nav.evaluate("(e)=>e.scrollWidth<=e.clientWidth+1")
    page.screenshot(path=f'qa-r6-{w}-r16-navigation.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Product atelier: integrate the independently verified material navigation with R10's product sizing
# and the three verified material detail dialogs. No new media or duplicate pack.
assert m['editorial_revision']=='281-r10-candidate' and sha(p)==m['index_sha256']
atelier = r"""<style id="r9-product-atelier">
#web-story #art-catalogue .ac-exhibition .ac-feature.r9-atelier .ac-pack img{max-width:94%;max-height:100%;width:auto;object-fit:contain;filter:none!important;transform:none!important;animation:none!important}
#web-story #art-catalogue .r9-atelier-link{display:flex;align-items:center;justify-content:center;box-sizing:border-box;width:100%;min-height:44px;padding:7px 4px;margin-top:6px;background:#454e34;color:#fff5e2!important;border:1px solid #7a8159;font:500 11px/1.35 Arial,sans-serif;text-decoration:none;text-align:center;letter-spacing:.04em}
#web-story #art-catalogue .r9-atelier-link:is(:hover,:focus-visible){background:#303925}
#web-story #art-catalogue .r9-atelier-link:focus-visible{outline:2px solid #7d5830;outline-offset:2px}
#aesoap-material-dialog{border-color:#9b8f6b!important}
#aesoap-material-dialog .material-link{background:#454e34!important}
#aesoap-material-dialog .material-close{width:44px;height:44px}
@media(max-width:599px){#web-story #art-catalogue .r9-atelier-link{font-size:10px;letter-spacing:0}}
</style><script id="r9-product-atelier-js">
(()=>{'use strict';
function init(){
 const root=document.getElementById('art-catalogue');if(!root)return;
 const features=root.querySelectorAll('#ac-compare .ac-exhibition .ac-feature'),craft=root.querySelector('#ac-craft');
 if(features.length!==1||!craft)return;
 const feature=features[0],pack=feature.querySelector('.ac-pack img');
 if(!pack||feature.querySelector('.r9-atelier-link'))return;
 feature.classList.add('r9-atelier');
 const link=document.createElement('a');link.className='r9-atelier-link';link.href='#ac-craft';link.textContent='Explore the materials →';feature.append(link);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',atelier+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),product_revision='281-r16-material-integrated-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   # Product detail uses one existing pack and the original material gallery.
   signature=page.locator('#art-catalogue #ac-compare .ac-exhibition .r9-atelier')
   assert signature.count()==1
   assert signature.locator('.ac-pack img').count()==1
   signature.scroll_into_view_if_needed()
   pack=signature.locator('.ac-pack img')
   pack.evaluate("(i)=>i.loading='eager'")
   pack.evaluate("(i)=>i.decode()")
   assert pack.evaluate("(i)=>i.naturalWidth>0 && i.naturalHeight>0")
   print('Signature source dimensions:',w,pack.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]"),flush=True)
   assert pack.evaluate("(i)=>getComputedStyle(i).filter")=='none'
   assert signature.locator('.r9-atelier-link').get_attribute('href')=='#ac-craft'
   assert signature.locator('.r9-atelier-link').evaluate("(e)=>e.getBoundingClientRect().height>=44")
   page.screenshot(path=f'qa-r6-{w}-signature-product.png')
   signature.locator('.r9-atelier-link').click()
   assert page.locator('#ac-craft').is_visible()
   gallery=page.locator('#art-catalogue .ac-gallery a')
   assert gallery.count()==3
   for card in gallery.all():
    card.scroll_into_view_if_needed()
    card.locator('img').evaluate("(i)=>i.loading='eager'")
    card.locator('img').evaluate("(i)=>i.decode()")
    card.click()
    detail=page.locator('#aesoap-material-dialog')
    assert detail.is_visible()
    assert detail.locator('h2').inner_text().strip()
    detail.locator('img').evaluate("(i)=>i.decode()")
    assert detail.locator('img').evaluate("(i)=>i.naturalWidth>0")
    detail.locator('.material-close').click()
    assert not detail.is_visible()
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')



# Collect per-chapter evidence, not just the presence of decorative CSS.
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
evidence="""   for chapter in chapters:
    detail=page.locator('section[id='+json.dumps(chapter['id'])+']').first
    detail.scroll_into_view_if_needed()
    chapter['visible']=detail.is_visible()
    chapter['geometry']=detail.evaluate("(e)=>{const r=e.getBoundingClientRect();return {left:r.left,right:r.right,width:r.width,height:r.height,scrollWidth:e.scrollWidth,clientWidth:e.clientWidth}}")
    chapter['image_sources']=detail.evaluate("(e)=>Array.from(e.querySelectorAll('img')).filter(i=>i.getBoundingClientRect().width>0).map(i=>({src:i.currentSrc||i.src,width:i.naturalWidth,height:i.naturalHeight,displayWidth:Math.round(i.getBoundingClientRect().width),displayHeight:Math.round(i.getBoundingClientRect().height),loaded:i.complete&&i.naturalWidth>0}))")
    chapter['motion_layer_count']=detail.locator(':scope > .r11-leaf-shadow').count()
    assert chapter['visible'] and chapter['geometry']['width']>0,chapter['id']
   data['visual_review_status']='pending human or actual screenshot review; geometry and asset inventory are not aesthetic approval'
"""
q=q.replace(anchor,evidence+anchor)
qa.write_text(q,encoding='utf-8')


# Reject the fake rockery built from a crop of the countertop. The original
# photograph contains a shallow green mound in a bowl, not verified waterfall
# geometry. Restore the intact photographic foreground until a separate,
# correctly lit and composited rockery asset has passed visual review.
assert m['library_material_revision']=='281-r15-candidate' and m['product_revision']=='281-r16-material-integrated-candidate' and sha(p)==m['index_sha256']
correction = """<style id="rockery-visual-correction">
#art-catalogue .r7-frame .r11-landscape,#art-catalogue .r8-scene .r11-stream{display:none!important}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',correction+'</body>'),encoding='utf-8')
# Retain the complete released film and extract real frames of the disputed
# matcha cutaway. Do not infer current footage from obsolete V47/V48 scripts.
film=site/m['film']
assert sha(film)==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
for i,t in enumerate([12.35,13.35,14.35,14.85,15.10,15.60,16.10,16.60,16.85,17.35]):
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(film),'-frames:v','1','-vf','scale=960:-2',f'qa-r6-matcha-{i:02d}-{t:.2f}.png'],check=True)
m.update(index_sha256=sha(p),rockery_visual_status='rejected-overlay-hidden-pending-real-asset',matcha_visual_status='actual-film-frames-extracted-pending-review')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
# Existing tests were validating the rejected polygon's visibility and
# computed water movement rather than a physically correct landscape.
# Replace only those assertions; retain insect, media, chapter, and dialog QA.
old="   assert rock.count()==1 and rock.is_visible()\n   dims=rock.evaluate(\"(e)=>({w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height})\")\n   assert dims['w']>=w*.10 and dims['h']>=w*.045,dims"
assert q.count(old)==1
q=q.replace(old,"   assert rock.count()==1 and not rock.is_visible()\n   assert hero.locator('.r8-scene .r11-stream').evaluate('(e)=>getComputedStyle(e).display')=='none'\n   assert hero.locator('.r7-frame .ac-concept-scene').is_visible()")
old="   assert hero.locator('.r11-landscape').evaluate('(e)=>getComputedStyle(e).display')!='none'"
assert q.count(old)==1
q=q.replace(old,"   assert hero.locator('.r11-landscape').evaluate('(e)=>getComputedStyle(e).display')=='none'")
# Hidden stream is intentionally not scored as natural water motion. Keep
# movement assertion for the independent insect, verify real light instead.
old="""   water=hero.locator('.r8-scene .water')
   a=water.evaluate("(e)=>getComputedStyle(e).strokeDashoffset")
   page.wait_for_timeout(350)
   b=water.evaluate("(e)=>getComputedStyle(e).strokeDashoffset")
   assert a!=b,(a,b)"""
assert q.count(old)==1
q=q.replace(old,"""   light=hero.locator('#daylight-beams')
   a=light.evaluate("(e)=>getComputedStyle(e).opacity")
   page.wait_for_timeout(350)
   b=light.evaluate("(e)=>getComputedStyle(e).opacity")
   assert a!=b,(a,b)""")
q=q.replace('qa-r11-{w}-','qa-r6-{w}-r11-').replace('qa-r10-{w}-','qa-r6-{w}-r10-')
qa.write_text(q,encoding='utf-8')


# R17 regression: use the same SVG scene coordinate system as the plate.
# The foreground flight is restricted to the upper botanical area rather
# than traversing the pump or label. Preserve all earlier motion tests.
assert sha(p)==m['index_sha256']
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   insect=hero.locator('#r9-insect')
   samples=insect.evaluate("(e)=>{const a=e.getAnimations()[0];const old=a.currentTime;a.pause();const out=[];for(let t=0;t<18000;t+=300){a.currentTime=t;const m=new DOMMatrix(getComputedStyle(e).transform);out.push([m.e,m.f]);}a.currentTime=old;a.play();return out}")
   assert len(samples)==60
   assert all(1315<=x<=1515 and 90<=y<=175 for x,y in samples),samples
   scene=hero.locator('.r8-scene')
   scene.evaluate("(s)=>{for(const a of s.getAnimations({subtree:true})){a.pause();a.currentTime=1800}}")
   page.screenshot(path=f'qa-r6-{w}-r17-flight-clearance.png')
   scene.evaluate("(s)=>{for(const a of s.getAnimations({subtree:true})){a.currentTime=10800}}")
   page.screenshot(path=f'qa-r6-{w}-r17-rest-clearance.png')
   scene.evaluate("(s)=>{for(const a of s.getAnimations({subtree:true})){a.currentTime=0;a.play()}}")
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')




# Mobile art direction: preserve one continuous photographic plane, enlarge the
# scene in its own frame, and keep every existing navigation link visible.
# The source plate and all co-registered SVG layers share the same transform.
assert sha(p)==m['index_sha256']
mobile="""<style id="r16-mobile-composition">
@media(max-width:599px){
#web-story #art-catalogue .ac-hero .ac-scene{aspect-ratio:4/3!important}
#web-story #art-catalogue .ac-hero .r7-frame{width:133.4%!important;left:-27.5%!important;top:0!important;transform:none!important}
#web-story #art-catalogue .ac-hero .ac-copy{padding-top:23px!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',mobile+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),mobile_composition_revision='281-r20-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   if w<600:
    page.evaluate('window.scrollTo(0,0)')
    nav=page.locator('body > header nav').first
    if nav.count()==0: nav=page.locator('header nav').first
    assert nav.is_visible()
    links=nav.locator('a').evaluate_all("(nodes)=>nodes.filter(n=>n.getBoundingClientRect().width>0).map(n=>{const r=n.getBoundingClientRect();return {text:n.textContent,left:r.left,right:r.right,top:r.top,bottom:r.bottom}})")
    assert len(links)>=6,links
    assert all(x['left']>=-1 and x['right']<=w+1 for x in links),links
    scene=hero.locator('.ac-scene')
    geom=scene.evaluate("(e)=>{const a=e.getBoundingClientRect(),b=e.querySelector('.r7-frame').getBoundingClientRect(),c=e.querySelector('.r11-rockery').getBoundingClientRect();return {sceneH:a.height,sceneW:a.width,frameW:b.width,rockL:c.left,rockR:c.right,sceneL:a.left,sceneR:a.right}}")
    assert geom['sceneH']>=geom['sceneW']*.72,geom
    assert geom['frameW']>=geom['sceneW']*1.3,geom
    assert hero.locator('.r11-landscape').evaluate('(e)=>getComputedStyle(e).display')=='none'
    assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2")
    page.screenshot(path=f'qa-r6-{w}-r19-mobile-composition.png')
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')



# Flower contact is calibrated to the actual 1672x941 photograph, specifically
# the bloom at (1467,169). Restore a small original photographic petal above
# the resting insect, not an invented vector flower or full-scene overlay.
assert sha(p)==m['index_sha256']
contact="""<style id="r20-flower-contact">
#art-catalogue .r8-scene .r20-petal{pointer-events:none;animation:r11-rest-visible 18s linear infinite}
</style><script id="r20-flower-contact-js">
(()=>{'use strict';function init(){const scene=document.querySelector('#art-catalogue .r8-scene'),insect=scene?.querySelector('#r9-insect');if(!insect||scene.querySelector('.r20-petal'))return;
const photo=document.querySelector('#art-catalogue .r7-frame .ac-concept-scene'),src=photo?.getAttribute('src');if(!src)return;
const ns='http://www.w3.org/2000/svg';const clip=document.createElementNS(ns,'clipPath');clip.id='r20-petal-mask';clip.setAttribute('clipPathUnits','userSpaceOnUse');const path=document.createElementNS(ns,'path');path.setAttribute('d','M1462 168 Q1457 161 1459 155 Q1463 151 1467 163 Q1470 151 1475 151 Q1479 156 1472 166 Q1488 163 1490 168 Q1486 174 1474 173 Q1480 182 1475 188 Q1470 185 1467 175 Q1457 182 1453 176 Q1452 173 1462 168 Z');clip.append(path);scene.querySelector('defs').append(clip);
const petal=document.createElementNS(ns,'image');petal.setAttribute('class','r20-petal');petal.setAttribute('href',src);petal.setAttribute('x','0');petal.setAttribute('y','0');petal.setAttribute('width','1672');petal.setAttribute('height','941');petal.setAttribute('clip-path','url(#r20-petal-mask)');insect.after(petal);
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',contact+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),flower_contact_revision='281-r20-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-r17-rest-clearance.png')"
assert q.count(anchor)==1
checks="""   petal=hero.locator('.r20-petal')
   assert petal.count()==1 and petal.get_attribute('clip-path')=='url(#r20-petal-mask)'
   assert petal.evaluate("(e)=>Number(getComputedStyle(e).opacity)")>.9
   assert hero.locator('#r9-insect .r9-rest').evaluate("(e)=>Number(getComputedStyle(e).opacity)")>.9
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R20: preserve the intact approved photograph and refine candlelight only.
# A real turning hand requires a verified motion asset, not a drawn hand.
assert sha(p)==m['index_sha256']
assert m['rockery_visual_status']=='rejected-overlay-hidden-pending-real-asset'
reading=r"""<style id="r20-candle-reading">
#art-catalogue .r8-scene .local-candle{animation:r20-candle-pool 5.4s ease-in-out infinite}
#art-catalogue .r8-scene .local-candle:nth-child(2){animation-delay:-1.3s;animation-duration:4.6s}
#art-catalogue .r8-scene .local-candle:nth-child(3){animation-delay:-2.2s;animation-duration:6.3s}
@keyframes r20-candle-pool{0%,100%{opacity:.71}19%{opacity:.82}37%{opacity:.68}59%{opacity:.77}81%{opacity:.73}}
#art-catalogue .r8-scene .local-candle>ellipse:last-child{animation:r20-candle-flame 2.6s ease-in-out infinite}
@keyframes r20-candle-flame{0%,100%{opacity:.83;transform:scale(.97,1)}25%{opacity:.95;transform:scale(1.03,1.08) rotate(1deg)}54%{opacity:.87;transform:scale(.98,.96) rotate(-1deg)}76%{opacity:.91;transform:scale(1.01,1.04)}}
#web-story #art-catalogue #ac-library .r20-reading-study{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,.7fr);align-items:center;gap:clamp(16px,4vw,64px);margin:clamp(16px,2vw,32px) 0 0;padding:clamp(12px,2vw,28px);border-top:1px solid #918365;background:#292d20;color:#f2e5cf;min-width:0}
#web-story #art-catalogue .r20-reading-study svg{display:block;width:100%;height:auto;aspect-ratio:640/400;border:1px solid #81775f}
#web-story #art-catalogue .r20-reading-study figcaption{font:400 clamp(19px,2vw,31px)/1.35 Georgia,serif;color:#f2e5cf;max-width:22ch}
#web-story .r20-reading-glow{mix-blend-mode:screen;animation:r20-candle-pool 5.4s ease-in-out infinite;animation-play-state:paused}
#web-story .r20-reading-active .r20-reading-glow{animation-play-state:running}
@media(max-width:599px){#web-story #art-catalogue #ac-library .r20-reading-study{grid-template-columns:minmax(0,1fr);padding:12px;gap:12px}}
@media(prefers-reduced-motion:reduce){#web-story .r20-reading-glow{animation:none!important;opacity:.71}}
</style><script id="r20-candle-reading-js">
(()=>{'use strict';function init(){
const root=document.getElementById('art-catalogue'),hero=root?.querySelector('.ac-hero'),library=root?.querySelector('#ac-library');
if(!hero||!library||library.querySelector('.r20-reading-study'))return;
const figure=document.createElement('figure');figure.className='r20-reading-study';
figure.innerHTML='<svg viewBox="420 430 640 400" role="img" aria-label="A woman reading by a softly glowing candle"><defs><radialGradient id="r20-study-candle"><stop stop-color="#ffd18c" stop-opacity=".27"/><stop offset=".45" stop-color="#eeb970" stop-opacity=".10"/><stop offset="1" stop-color="#eeb970" stop-opacity="0"/></radialGradient></defs><image href="media/home-reading-plate-r7.webp" width="1672" height="941"/><ellipse class="r20-reading-glow" cx="474" cy="753" rx="46" ry="55" fill="url(#r20-study-candle)" aria-hidden="true"/></svg><figcaption>A quiet moment for herself.</figcaption>';
library.append(figure);
const mq=matchMedia('(prefers-reduced-motion: reduce)');let visible=false;
const sync=()=>{const r=figure.getBoundingClientRect();const intersects=r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth;const active=intersects&&!document.hidden&&!mq.matches&&document.documentElement.dataset.aesoapPageActive!=='false';figure.classList.toggle('r20-reading-active',active);};
let measureQueued=false;const measure=()=>{if(measureQueued)return;measureQueued=true;requestAnimationFrame(()=>{measureQueued=false;sync()})};window.addEventListener('scroll',measure,{passive:true});window.addEventListener('resize',measure,{passive:true});window.addEventListener('load',measure,{once:true});
new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-aesoap-page-active']});
new MutationObserver(sync).observe(figure,{childList:true,subtree:true});
window.addEventListener('pageshow',sync);
if('IntersectionObserver'in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync()},{threshold:.02}).observe(figure);else visible=true;
document.addEventListener('visibilitychange',sync);mq.addEventListener?.('change',sync);new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['data-r8-paused']});sync();
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',reading+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),reading_motion_revision='281-r20-candle-candidate',reading_hand_motion_status='unverified; no synthetic paper or hand layer published')
r.write_text(json.dumps(m,indent=2)+'\n')

q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   assert hero.locator('.local-candle').count()==3
   candle=hero.locator('.local-candle').first
   assert candle.evaluate("(e)=>getComputedStyle(e).animationName")=='r20-candle-pool'
   study=page.locator('.r20-reading-study')
   study.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('.r20-reading-study').classList.contains('r20-reading-active')")
   assert study.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2')
   glow=study.locator('.r20-reading-glow')
   levels=glow.evaluate('''(e)=>{const a=e.getAnimations()[0];a.pause();a.currentTime=0;const x=getComputedStyle(e).opacity;a.currentTime=1000;const y=getComputedStyle(e).opacity;a.play();return [x,y]}''')
   assert levels[0]!=levels[1],levels
   page.screenshot(path=f'qa-r6-{w}-r20-library-candle.png')
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R21: the art-directed homepage is a presentation, not an animation demo.
# Visibility, intersection and page lifecycle govern motion without controls.
assert sha(p)==m['index_sha256']
clean="""<style id="r21-quiet-home">
#art-catalogue .ac-hero:not([data-r7-active=true]) :is(.r7-frame,.r7-frame *,.ac-photo-shadow){animation-play-state:paused!important}
#art-catalogue .ac-hero:not([data-r7-active=true]) .r7-frame::before,#art-catalogue .ac-hero:not([data-r7-active=true]) .r7-frame::after,#art-catalogue .ac-hero:not([data-r7-active=true]) .ac-photo-shadow::before,#art-catalogue .ac-hero:not([data-r7-active=true]) .ac-photo-shadow::after{animation-play-state:paused!important}
#art-catalogue .ac-hero .r8-motion-toggle,#art-catalogue .ac-hero [data-animation-control]{display:none!important}
@media(prefers-reduced-motion:reduce){#art-catalogue .ac-hero .r7-frame *{animation-play-state:paused!important}}
</style><script id="r21-quiet-home-js">
(()=>{'use strict';function init(){const h=document.querySelector('#art-catalogue .ac-hero');if(!h)return;
let onScreen=false,pageActive=true;const mq=matchMedia('(prefers-reduced-motion: reduce)');
const sync=()=>{const available=pageActive&&!document.hidden&&!mq.matches;document.documentElement.dataset.aesoapPageActive=String(available);const active=available&&onScreen;h.dataset.r7Active=String(active);h.dataset.r8Paused=String(!active)};
const measure=()=>{const r=h.getBoundingClientRect();onScreen=r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth;sync()};
if('IntersectionObserver'in window)new IntersectionObserver(entries=>{onScreen=entries[0].isIntersecting;sync()},{threshold:0}).observe(h);
else{window.addEventListener('scroll',measure,{passive:true});window.addEventListener('resize',measure,{passive:true})}
document.addEventListener('visibilitychange',()=>{if(document.hidden)sync();else measure()});window.addEventListener('pagehide',()=>{pageActive=false;sync()});window.addEventListener('pageshow',()=>{pageActive=true;measure()});if(mq.addEventListener)mq.addEventListener('change',sync);else mq.addListener(sync);
const technical=/^(?:animated background|background animation|animation background|pause animation|resume animation|pause motion|resume motion|live background|animation preview|motion preview)$/i;
for(const e of h.querySelectorAll('button,small,span,p,figcaption')){if(e.children.length===0&&technical.test(e.textContent.trim()))e.remove()}
h.querySelectorAll('.r8-motion-toggle,[data-animation-control]').forEach(e=>e.remove());measure();
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init()})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',clean+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),homepage_presentation_revision='281-r22-auto-motion-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   assert hero.locator('.r8-motion-toggle,[data-animation-control]').count()==0
   assert hero.locator('.r8-bag-trigger').is_visible()
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   insect=hero.locator('#r9-insect')
   assert insect.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='running'
   page.locator('#wl-11').scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='false'")
   assert insect.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   assert insect.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='running'
   # The library is independently active when the homepage is off-screen.
   study=page.locator('.r20-reading-study')
   study.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('.r20-reading-study').classList.contains('r20-reading-active')")
   assert study.locator('.r20-reading-glow').evaluate("(e)=>getComputedStyle(e).animationPlayState")=='running'
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   # Simulated document visibility event verifies the exact browser handler.
   page.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,value:true});document.dispatchEvent(new Event('visibilitychange'))}")
   assert insect.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
   page.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}")
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   # Deterministic page lifecycle events plus real viewport transitions.
   page.evaluate("()=>window.dispatchEvent(new PageTransitionEvent('pagehide'))")
   assert insect.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
   page.evaluate("()=>window.dispatchEvent(new PageTransitionEvent('pageshow'))")
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   assert insect.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='running'
   page.screenshot(path=f'qa-r6-{w}-r22-clean-home.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R22: visibly changing local illumination and a photographic page-surface
# study. This is a decorative page animation, not real hand performance.
assert sha(p)==m['index_sha256']
assert m['reading_motion_revision']=='281-r20-candle-candidate'
visible_reading=r"""<style id="r22-visible-reading">
#web-story #art-catalogue .r8-scene .r22-candle-light,#web-story .r20-reading-study .r22-candle-light{mix-blend-mode:screen;animation:r22-warmth 4.1s ease-in-out infinite;pointer-events:none;animation-play-state:paused}
#web-story #art-catalogue .ac-hero[data-r7-active=true]:not([data-r8-paused=true]) .r22-candle-light,#web-story .r20-reading-active .r22-candle-light{animation-play-state:running}
#web-story .r22-candle-light:nth-of-type(2){animation-delay:-1.4s}
@keyframes r22-warmth{0%,100%{opacity:.34}23%{opacity:.91}44%{opacity:.48}61%{opacity:.78}82%{opacity:.42}}
#web-story .r22-page{transform-box:view-box;transform-origin:892px 650px;opacity:0;animation:r22-page-cycle 9s ease-in-out infinite;animation-play-state:paused;pointer-events:none}
#web-story #art-catalogue .ac-hero[data-r7-active=true]:not([data-r8-paused=true]) .r22-page,#web-story .r20-reading-active .r22-page{animation-play-state:running}
@keyframes r22-page-cycle{0%,12%,61%,100%{opacity:0;transform:scaleX(1) rotate(0deg)}16%{opacity:.72;transform:scaleX(.92) rotate(-4deg)}27%{opacity:1;transform:scaleX(.38) rotate(-14deg)}37%{opacity:1;transform:scaleX(-.28) rotate(10deg)}48%{opacity:.84;transform:scaleX(-.98) rotate(4deg)}57%{opacity:0;transform:scaleX(-1) rotate(0deg)}}
@media(prefers-reduced-motion:reduce){#web-story .r22-page{animation:none!important;opacity:0!important}#web-story .r22-candle-light{animation:none!important;opacity:.4}}
</style><script id="r22-visible-reading-js">
(()=>{'use strict';function init(){
const hero=document.querySelector('#art-catalogue .ac-hero'),home=hero?.querySelector('.r8-scene'),study=document.querySelector('.r20-reading-study svg');
if(!home||!study||home.querySelector('.r22-page'))return;
for(const [svg,suffix,points] of [[home,'home',[[278,301,43,57],[474,749,62,62],[1534,681,107,106]]],[study,'library',[[474,749,62,62]]]]){
const grad='r22-glow-'+suffix,clip='r22-paper-'+suffix;
const defs='<defs><radialGradient id="'+grad+'"><stop stop-color="#ffcb79" stop-opacity=".48"/><stop offset=".32" stop-color="#ffbd62" stop-opacity=".25"/><stop offset="1" stop-color="#ffbd62" stop-opacity="0"/></radialGradient><clipPath id="'+clip+'"><path d="M892 650 Q912 634 940 635 L932 644 Q909 646 892 650 Z"/></clipPath></defs>';
const glow=points.map(([x,y,rx,ry])=>'<ellipse class="r22-candle-light" cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" fill="url(#'+grad+')" aria-hidden="true"/>').join('');
const page='<g class="r22-page" aria-hidden="true"><path d="M892 650 Q917 623 947 632 Q936 648 915 659 L892 654 Z" fill="#cab58e" stroke="#9d8461" stroke-width=".7"/><image href="media/home-reading-plate-r7.webp" width="1672" height="941" clip-path="url(#'+clip+')"/><path d="M897 648 Q917 633 938 634" fill="none" stroke="#ead6b0" stroke-width="1"/></g>';
svg.insertAdjacentHTML('beforeend',defs+glow+page);
}
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();window.addEventListener('load',init,{once:true});})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',visible_reading+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),reading_visible_revision='281-r22-candidate',reading_hand_motion_status='decorative page-surface motion only; real hand performance not verified')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   for area,label in [(hero,'home'),(page.locator('.r20-reading-study'),'library')]:
    area.scroll_into_view_if_needed()
    page.wait_for_function("(sel)=>{const e=document.querySelector(sel+' .r22-page');return e&&getComputedStyle(e).animationPlayState==='running'}",arg='#art-catalogue .ac-hero' if label=='home' else '.r20-reading-study')
    paper=area.locator('.r22-page')
    glow=area.locator('.r22-candle-light').last
    assert paper.count()==1
    measurements=glow.evaluate('''(e)=>{const a=e.getAnimations()[0];a.pause();const t=a.effect.getTiming(),delay=Number(t.delay),duration=Number(t.duration);a.currentTime=delay+duration;const x=Number(getComputedStyle(e).opacity);a.currentTime=delay+duration*1.23;const y=Number(getComputedStyle(e).opacity);return [x,y,delay,duration]}''')
    assert abs(measurements[1]-measurements[0])>.35,measurements
    # Compare actual rendered pixels in the candle ROI with every unrelated
    # running animation temporarily frozen. No computed-style-only pass.
    frozen=area.evaluate("e=>e.getAnimations({subtree:true}).map(a=>({state:a.playState,time:a.currentTime})).length")
    assert frozen>0
    area.evaluate("e=>{e.__r22Frozen=e.getAnimations({subtree:true}).map(a=>[a,a.playState]);for(const [a] of e.__r22Frozen)a.pause()}")
    clip=glow.bounding_box()
    assert clip and clip['width']>8 and clip['height']>8,clip
    vp=page.viewport_size
    x=max(0,clip['x']);y=max(0,clip['y'])
    crop={'x':x,'y':y,'width':min(vp['width'],clip['x']+clip['width'])-x,'height':min(vp['height'],clip['y']+clip['height'])-y}
    assert crop['width']>8 and crop['height']>8,crop
    low=f'qa-r6-{w}-r22-{label}-candle-low.png'
    high=f'qa-r6-{w}-r22-{label}-candle-high.png'
    glow.evaluate("(e)=>{const a=e.getAnimations()[0],t=a.effect.getTiming();a.currentTime=Number(t.delay)+Number(t.duration)}")
    page.screenshot(path=low,clip=crop)
    glow.evaluate("(e)=>{const a=e.getAnimations()[0],t=a.effect.getTiming();a.currentTime=Number(t.delay)+Number(t.duration)*1.23}")
    page.screenshot(path=high,clip=crop)
    # FFmpeg is already installed by the release pipeline; measure decoded RGB.
    import subprocess
    pixels=[subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-']) for p in [low,high]]
    assert len(pixels[0])==len(pixels[1]) and len(pixels[0])>0
    delta=sum(abs(a-b) for a,b in zip(*pixels))/len(pixels[0])
    assert delta>=1.0,(label,w,delta)
    print('R22 rendered candle RGB difference:',w,label,delta,flush=True)
    area.evaluate("e=>{for(const [a,s] of e.__r22Frozen)if(s==='running')a.play();delete e.__r22Frozen}")
    glow.evaluate("(e)=>e.getAnimations()[0].play()")
    paper.evaluate("(e)=>{const a=e.getAnimations()[0];a.pause();a.currentTime=0}")
    page.screenshot(path=f'qa-r6-{w}-r22-{label}-before.png')
    paper.evaluate("(e)=>{e.getAnimations()[0].currentTime=1270}")
    assert paper.evaluate("(e)=>Number(getComputedStyle(e).opacity)")>.7
    page.screenshot(path=f'qa-r6-{w}-r22-{label}-during.png')
    paper.evaluate("(e)=>e.getAnimations()[0].play()")
    print('R22 local glow:',w,label,measurements,flush=True)
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R23 translucent window light. Photo-space light source and receiver masks,
# not a yellow wash or independently moving opaque beam polygons.
assert m['homepage_presentation_revision']=='281-r22-auto-motion-candidate' and m['reading_visible_revision']=='281-r22-candidate' and sha(p)==m['index_sha256']
windowlight=r"""<style id="r23-translucent-daylight">
#art-catalogue .r8-scene #window-light{mix-blend-mode:screen}
#art-catalogue .r8-scene #daylight-beams{filter:none!important;animation:r23-transmitted-light 16s ease-in-out infinite alternate;transform:none!important}
#art-catalogue .r8-scene #daylight-receiver{animation:r23-reflected-light 16s ease-in-out infinite alternate;transform:none!important}
#art-catalogue .r8-scene .r23-air-rays{filter:url(#r23-air-soft);opacity:.70}
#art-catalogue .r8-scene .r23-glass-luminance{opacity:.60}
#art-catalogue .r8-scene .r23-receiver-photo{opacity:.45;filter:url(#r23-photometric-gain)}
@keyframes r23-transmitted-light{0%{opacity:.45}43%{opacity:.72}100%{opacity:.94}}
@keyframes r23-reflected-light{0%{opacity:.40}43%{opacity:.65}100%{opacity:.85}}
@media(prefers-reduced-motion:reduce){#art-catalogue .r8-scene #daylight-beams,#art-catalogue .r8-scene #daylight-receiver{animation:none!important}}
</style><script id="r23-translucent-daylight-js">
(()=>{'use strict';function init(){
 const scene=document.querySelector('#art-catalogue .r8-scene'),photo=document.querySelector('#art-catalogue .r7-frame .ac-concept-scene'),source=scene?.querySelector('#window-light'),beam=source?.querySelector('#daylight-beams'),recv=source?.querySelector('#daylight-receiver');
 if(!scene||!photo||!source||!beam||!recv||scene.querySelector('#r23-air-soft'))return;
 const defs=source.querySelector('defs'),ns='http://www.w3.org/2000/svg';
 // Window, plaster wall and table share photo coordinates. Exclude the
 // opaque bottle, pump, reader and foreground flowers from the air pass.
 defs.insertAdjacentHTML('beforeend', '<filter id="r23-air-soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="23"/></filter><filter id="r23-mask-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10"/></filter><filter id="r23-photometric-gain" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="linear" slope="1.08"/><feFuncG type="linear" slope="1.07"/><feFuncB type="linear" slope="1.045"/></feComponentTransfer></filter><linearGradient id="r23-ray" gradientUnits="userSpaceOnUse" x1="1120" y1="115" x2="700" y2="715"><stop stop-color="#fff5df" stop-opacity=".24"/><stop offset=".24" stop-color="#ffefd0" stop-opacity=".17"/><stop offset=".67" stop-color="#f3ddbc" stop-opacity=".075"/><stop offset="1" stop-color="#f3ddbc" stop-opacity="0"/></linearGradient><radialGradient id="r23-window-aura"><stop stop-color="#fffbef" stop-opacity=".22"/><stop offset=".48" stop-color="#ffefd4" stop-opacity=".08"/><stop offset="1" stop-color="#ffefd4" stop-opacity="0"/></radialGradient><radialGradient id="r23-wall-light"><stop stop-color="#fff2dc" stop-opacity=".20"/><stop offset=".48" stop-color="#ffedd0" stop-opacity=".09"/><stop offset="1" stop-color="#ffedd0" stop-opacity="0"/></radialGradient><mask id="r23-air-occlusion" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="white"/><g fill="black" filter="url(#r23-mask-soft)"><path d="M1080 230H1360V824H1100L1060 776V435L1110 370Z"/><path d="M570 455Q695 409 803 477L850 591 948 618 1010 775H531L500 615Z"/><path d="M1300 0H1672V940H1360V535L1460 400 1330 160Z"/><path d="M0 0H530V941H0Z"/></g></mask><mask id="r23-window-glass" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="black"/><g fill="white" filter="url(#r23-mask-soft)"><path d="M1040 145Q1080 75 1150 57L1156 220 1040 232Z"/><path d="M1040 252L1080 246 1080 389 1040 396Z"/><path d="M1040 420L1080 410 1080 535 1040 546Z"/><path d="M1040 570L1080 557 1080 678 1040 690Z"/><path d="M1285 113L1418 146 1418 250 1305 242Z"/><path d="M1325 275L1418 278 1418 389 1325 388Z"/></g></mask><mask id="r23-receiver-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="black"/><g fill="white" filter="url(#r23-mask-soft)"><path d="M926 183L1006 135 1007 254 923 309Z"/><path d="M911 326L1006 277 1006 384 908 449Z"/><path d="M899 464L1005 405 1005 531 914 584Z"/><path d="M943 595L1005 553 1003 666 967 692Z"/><path d="M828 816L1046 801 1075 842 845 870Z"/></g></mask>');
 // Keep the original animation hook IDs and use fixed source directions.
 beam.innerHTML='<g mask="url(#r23-air-occlusion)"><ellipse cx="1115" cy="212" rx="175" ry="211" fill="url(#r23-window-aura)"/><g class="r23-air-rays"><path d="M1040 156L1092 146 739 715 623 769Z" fill="url(#r23-ray)"/><path d="M1143 104L1184 112 876 610 802 661Z" fill="url(#r23-ray)"/><path d="M1251 134L1293 154 946 722 864 757Z" fill="url(#r23-ray)"/></g></g>';
 const copy=(parent,cls,mask)=>{const im=document.createElementNS(ns,'image');im.setAttribute('href',photo.getAttribute('src'));im.setAttribute('width','1672');im.setAttribute('height','941');im.setAttribute('class',cls);im.setAttribute('mask','url(#'+mask+')');parent.append(im);};
 copy(beam,'r23-glass-luminance','r23-window-glass');
 recv.innerHTML='<ellipse cx="961" cy="402" rx="105" ry="257" fill="url(#r23-wall-light)" mask="url(#r23-receiver-mask)"/>';
 // Reuse original photographic texture in the receiving illumination; dark
 // mullions and stone pores remain defined, unlike a painted opaque stripe.
 copy(recv,'r23-receiver-photo','r23-receiver-mask');
 source.dataset.lightModel='masked-translucent-window';
 }if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',windowlight+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
assert sha(asset)==m['homepage_plate_sha256']
m.update(index_sha256=sha(p),window_light_revision='281-r25-translucent-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   beam=hero.locator('#daylight-beams')
   recv=hero.locator('#daylight-receiver')
   assert hero.locator('#window-light').get_attribute('data-light-model')=='masked-translucent-window'
   assert hero.locator('.r23-glass-luminance').get_attribute('mask')=='url(#r23-window-glass)'
   assert hero.locator('.r23-receiver-photo').get_attribute('mask')=='url(#r23-receiver-mask)'
   assert beam.evaluate("(e)=>getComputedStyle(e).animationName")=='r23-transmitted-light'
   assert recv.evaluate("(e)=>getComputedStyle(e).animationName")=='r23-reflected-light'
   # Freeze other animation layers, compare actual rendered light phases.
   page.evaluate("()=>{window.__r25Frozen=document.getAnimations().map(a=>[a,a.playState]);for(const [a,s] of window.__r25Frozen)if(s==='running')a.pause()}")
   def set_light_phase(t):
    for el in [beam,recv]:
     el.evaluate("(e,t)=>{e.getAnimations()[0].currentTime=t}",t)
   set_light_phase(0)
   a=page.screenshot(path=f'qa-r6-{w}-r23-window-soft.png')
   set_light_phase(16000)
   b=page.screenshot(path=f'qa-r6-{w}-r23-window-bright.png')
   assert a!=b,'No change in captured pixels'
   if w==1440:
    import base64
    metrics=page.evaluate('''async (args)=>{
     const [a,b]=await Promise.all(args.map(async s=>{const i=new Image();i.src='data:image/png;base64,'+s;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const ctx=c.getContext('2d');ctx.drawImage(i,0,0);return ctx.getImageData(0,0,i.width,i.height)}));
     const f=document.querySelector('.r7-frame').getBoundingClientRect(),points=[[965,370],[1050,300],[1210,600]];
     return points.map(([x,y])=>{const px=Math.round(f.left+x*f.width/1672),py=Math.round(f.top+y*f.height/941);if(px<16||py<16||px>=a.width-16||py>=a.height-16)return null;
     let sum=0;for(let dy=-12;dy<=12;dy++)for(let dx=-12;dx<=12;dx++){const k=((py+dy)*a.width+px+dx)*4;sum+=.2126*(b.data[k]-a.data[k])+.7152*(b.data[k+1]-a.data[k+1])+.0722*(b.data[k+2]-a.data[k+2])}return sum/625})}''',[base64.b64encode(a).decode(),base64.b64encode(b).decode()])
    print('R23 actual window/wall/label luminance delta:',metrics,flush=True)
    assert any(x is not None and x>.15 for x in metrics[:2]),metrics
    assert metrics[2] is None or abs(metrics[2])<2,metrics
   page.evaluate("()=>{for(const [a,s] of window.__r25Frozen)if(s==='running')a.play();delete window.__r25Frozen}")
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')


# R22: shared premium shopping shell. Reuse R8's single demo bag and
# original product detail; no duplicate cart state or real account/payment.
assert m['reading_motion_revision']=='281-r20-candle-candidate' and sha(p)==m['index_sha256']
shopping=r"""<style id="r22-global-shopping">
body.delivery-v77.web-first:not(.vdeck-on)>header{flex-wrap:wrap!important;gap:4px 14px!important;align-items:center!important}
body.delivery-v77.web-first:not(.vdeck-on)>header.r22-pin{position:sticky!important;top:0;z-index:1000}
body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{display:flex;align-items:center;justify-content:flex-end;gap:4px;flex:0 0 auto;margin-left:auto;max-width:100%;min-width:0}
.r22-global-tools .r22-control{box-sizing:border-box;min-height:44px;min-width:44px;display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:6px 9px;border:1px solid #cdbb8d55;background:transparent;color:#f5e8ce!important;font:500 11px/1.25 system-ui,sans-serif;text-decoration:none;white-space:nowrap;border-radius:0;cursor:pointer}
.r22-global-tools .r22-control svg{width:17px;height:17px;flex:none;fill:none;stroke:currentColor;stroke-width:1.45;stroke-linecap:round;stroke-linejoin:round}
.r22-global-tools .r22-control:is(:hover,:focus-visible){background:#515a3d;border-color:#a8a880}
.r22-global-tools .r22-control:focus-visible,#r22-account-dialog button:focus-visible,#r12-product-dialog .r22-detail-add:focus-visible{outline:2px solid #d4b36c;outline-offset:2px}
.r22-global-tools .r22-count{font-variant-numeric:tabular-nums;min-width:13px;text-align:center}
#r12-product-dialog .r22-detail-add,#art-catalogue .r22-final-shop{display:inline-flex;min-height:44px;align-items:center;justify-content:center;box-sizing:border-box;padding:10px 16px;margin:0 8px 8px 0;background:#414b34;border:1px solid #414b34;color:#fff4df!important;font:400 14px/1.4 Georgia,serif;text-decoration:none;cursor:pointer}
#r12-product-dialog .r22-detail-add:hover,#art-catalogue .r22-final-shop:hover{background:#535e44}
#r22-account-dialog{box-sizing:border-box;width:min(440px,calc(100% - 28px));padding:clamp(20px,4vw,34px);max-height:calc(100% - 28px);overflow:auto;color:#352c1e;background:#f1e5cd;border:1px solid #a89675}
#r22-account-dialog::backdrop{background:#211b13b8}
#r22-account-dialog h2{font:400 30px/1.25 Georgia,serif;margin:0 0 12px}
#r22-account-dialog p{font:14px/1.65 system-ui,sans-serif;margin:0 0 20px}
#r22-account-dialog button{background:#414b34;border:1px solid #414b34;color:#fff4df;min-height:44px;padding:8px 18px;cursor:pointer}
html:has(body.delivery-v77.web-first:not(.vdeck-on)){scroll-padding-top:var(--r22-header-height,144px)!important}
@media(max-width:1049px) and (min-width:600px){body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{flex:0 0 auto;gap:4px}}
@media(max-width:599px){body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{order:1;gap:3px;margin-left:auto}body.delivery-v77.web-first:not(.vdeck-on)>header>nav{order:2}.r22-global-tools .r22-control{padding:6px;min-width:44px}.r22-global-tools .r22-account-label{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}.r22-global-tools .r22-control svg{width:16px;height:16px}}
</style><script id="r22-global-shopping-js">
(()=>{'use strict';function init(){
 const header=document.querySelector('body > header'),root=document.getElementById('art-catalogue'),bag=document.getElementById('r8-bag-dialog'),detail=document.getElementById('r12-product-dialog');
 if(!header||!root||!bag||!detail||header.querySelector('.r22-global-tools'))return;
 const tools=document.createElement('div');tools.className='r22-global-tools';tools.setAttribute('role','group');tools.setAttribute('aria-label','Shop and account demonstration');
 tools.innerHTML='<a class="r22-control r22-shop" href="#ac-compare"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="8" width="14" height="12" rx="1"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>Shop</a><button type="button" class="r22-control r22-account" aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="3.4"/><path d="M5 20v-2a7 7 0 0 1 14 0v2"/></svg><span class="r22-account-label">Account</span></button><button type="button" class="r22-control r22-bag" data-aesoap-global-bag aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h16l-1 13H5L4 8Z"/><path d="M8 10V6a4 4 0 0 1 8 0v4"/></svg>Bag <span class="r22-count" data-aesoap-bag-count aria-live="polite">0</span></button>';
 header.append(tools);const position=getComputedStyle(header).position;if(position!=='fixed'&&position!=='sticky')header.classList.add('r22-pin');
 tools.querySelector('[data-aesoap-bag-count]').textContent=root.querySelector('.r8-count').textContent;
 const size=()=>document.documentElement.style.setProperty('--r22-header-height',Math.ceil(header.getBoundingClientRect().height+12)+'px');size();if('ResizeObserver'in window)new ResizeObserver(size).observe(header);
 const button=tools.querySelector('.r22-account'),account=document.createElement('dialog');account.id='r22-account-dialog';account.setAttribute('aria-labelledby','r22-account-title');account.innerHTML='<h2 id="r22-account-title">Your account</h2><p>This is a classroom concept. No real account is created, and no personal information is collected.</p><button type="button" class="r22-account-close">Return to the website</button>';document.body.append(account);button.addEventListener('click',()=>account.showModal());account.querySelector('button').addEventListener('click',()=>account.close());account.addEventListener('close',()=>button.focus());
 const buy=document.createElement('button');buy.type='button';buy.className='r22-detail-add';buy.setAttribute('data-aesoap-global-add','');buy.textContent='Add to demo bag';detail.querySelector('.r12-done').before(buy);
 const final=root.querySelector('#ac-finale .ac-bandcopy');if(final){const a=document.createElement('a');a.href='#ac-compare';a.className='r22-final-shop';a.textContent='Explore hand washes';final.append(a)}
 }if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',shopping+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),global_shopping_revision='281-r25-integrated-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   tools=page.locator('body > header > .r22-global-tools')
   assert tools.count()==1
   assert page.locator('#r8-bag-dialog').count()==1
   assert tools.locator('.r22-control').count()==3
   assert all(x>=44 for x in tools.locator('.r22-control').evaluate_all('(e)=>e.map(n=>n.getBoundingClientRect().height)'))
   assert tools.evaluate('(e)=>{const r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth+1}')
   original_qty=int(hero.locator('.r8-count').inner_text())
   assert tools.locator('.r22-count').inner_text()==str(original_qty)
   for section in ['#intro','#ac-library','#wl-11']:
    page.locator(section).scroll_into_view_if_needed()
    assert tools.locator('.r22-bag').evaluate('(e)=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}')
    tools.locator('.r22-bag').click()
    bag=page.locator('#r8-bag-dialog')
    assert bag.is_visible() and bag.locator('.r8-qty').inner_text()==str(original_qty)
    bag.locator('.r8-close').click()
    assert tools.locator('.r22-bag').evaluate('(e)=>document.activeElement===e')
   tools.locator('.r22-account').click()
   account=page.locator('#r22-account-dialog')
   assert account.is_visible() and account.locator('input,form').count()==0
   account.locator('.r22-account-close').click()
   assert not account.is_visible()
   tools.locator('.r22-shop').click()
   assert page.locator('#ac-compare').is_visible()
   page.locator('.r12-detail-trigger').click()
   detail=page.locator('#r12-product-dialog')
   detail.locator('.r22-detail-add').click()
   assert not detail.is_visible() and bag.is_visible()
   assert bag.locator('.r8-qty').inner_text()==str(original_qty+1)
   assert hero.locator('.r8-count').inner_text()==tools.locator('.r22-count').inner_text()==str(original_qty+1)
   bag.locator('.r8-minus').click()
   assert tools.locator('.r22-count').inner_text()==str(original_qty)
   bag.locator('.r8-close').click()
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   hero.scroll_into_view_if_needed()
   page.screenshot(path=f'qa-r6-{w}-r22-global-shop.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R28: remove residual decorative background-animation controls across the
# actual assembled site, including legacy scripts and old entry routes.
# Film playback, presentation navigation and shopping are explicitly excluded.
assert sha(p)==m['index_sha256']
quiet_controls=r"""<script id="r28-quiet-decorative-controls">
(()=>{'use strict';
const candidates='button,[role="button"],input[type="button"],input[type="reset"],a[href="#"],[data-animation-control],[data-motion-control]';
const known='[data-animation-control],[data-motion-control],.r8-motion-toggle,.ac-motion-toggle,.ac-animation-toggle,.ac-background-toggle,.ac-motion-control,#pauseMotion,#backgroundAnimation,#pauseAnimation,#resumeAnimation,#resetAnimation';
const reserved='#parody,.vd-film,.v279-controls,video,audio,dialog,.r22-global-tools,.r8-actions .r8-bag-trigger';
const normalize=x=>String(x||'').normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}\s]/gu,' ').replace(/\s+/g,' ').trim();
const forbidden=/^(?:back\s*zero|background|background scene|background motion|background animation|animated background|animation background|live background|background on|background off|(?:pause|play|resume|stop|start|reset|restart|post)(?: background)? (?:animation|motion|animations)|animation (?:on|off|paused|playing)|motion (?:on|off|paused|playing)|animation preview|motion preview|背景动画|背景|暂停动画|播放动画|恢复动画|重置动画)$/i;
const removed=[];
function labels(e){return [e.textContent,e.getAttribute('aria-label'),e.getAttribute('title'),e.value].map(normalize).filter(Boolean)}
function isDecorative(e){if(e.closest(reserved))return false;return e.matches(known)||labels(e).some(v=>forbidden.test(v))}
function record(e){return {tag:e.tagName,id:e.id,cls:typeof e.className==='string'?e.className:'',labels:labels(e).slice(0,4)}}
function removeControls(){for(const e of document.querySelectorAll(candidates+','+known)){if(isDecorative(e)){removed.push(record(e));e.remove()}}}
function init(){removeControls();window.__aesoapDecorativeAudit={removed,remaining:()=>[...document.querySelectorAll(candidates+','+known)].filter(isDecorative).map(record),controls:()=>[...document.querySelectorAll(candidates)].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(record)};let pending=false;new MutationObserver(()=>{if(pending)return;pending=true;queueMicrotask(()=>{pending=false;removeControls()})}).observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['aria-label','title','data-animation-control','data-motion-control']});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',quiet_controls+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),decorative_controls_revision='281-r28-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   # Audit the whole rendered document, not just the newly built hero.
   page.wait_for_function("()=>!!window.__aesoapDecorativeAudit")
   actual=page.evaluate("()=>({removed:window.__aesoapDecorativeAudit.removed,remaining:window.__aesoapDecorativeAudit.remaining(),visible:window.__aesoapDecorativeAudit.controls()})")
   assert actual['remaining']==[],actual
   print('R28 whole-site control inventory:',w,json.dumps(actual,ensure_ascii=False),flush=True)
   assert hero.locator('.r8-bag-trigger').is_visible()
   assert page.locator('body > header .r22-global-tools .r22-bag').count()==1
   assert page.locator('#parody .vd-film video').count()==1
   # Prove legacy controls arriving after startup are removed too. This is
   # synthetic regression evidence, separately labeled from actual removals.
   page.evaluate("()=>{for(const t of ['Background','Back zero','Pause animation','Post animation']){const b=document.createElement('button');b.dataset.r28Test='1';b.textContent=t;document.body.append(b)}}")
   page.wait_for_function("()=>!document.querySelector('[data-r28-test]')")
   assert page.evaluate("()=>window.__aesoapDecorativeAudit.remaining().length===0")
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   assert hero.locator('#r9-insect').evaluate("(e)=>getComputedStyle(e).animationPlayState")=='running'
   page.screenshot(path=f'qa-r6-{w}-r28-clean-home.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R21: real multi-panel editorial hierarchy; archive photographs retain their
# native detail instead of being enlarged to fill every card.
assert sha(p)==m['index_sha256']
assert m['flower_contact_revision']=='281-r20-candidate' and m['global_shopping_revision']=='281-r25-integrated-candidate' and m['window_light_revision']=='281-r25-translucent-candidate'
panels=r"""<style id="reference-281-r21-multipanel">
#web-story :is(#wl-4,#wl-5,#wl-7) .visual-scene{min-height:0!important;gap:clamp(20px,3.5vw,48px)!important;align-items:start!important}
#web-story :is(#wl-4,#wl-5,#wl-7) .visual-heading{font-weight:400!important;font-size:clamp(32px,4.1vw,64px)!important;line-height:1.09!important;letter-spacing:-.03em!important;max-width:23ch!important}
#web-story :is(#wl-4,#wl-5,#wl-7) .visual-keywords{gap:4px 20px!important;margin-top:18px!important}
#web-story :is(#wl-4,#wl-5,#wl-7) .visual-keywords li{font-size:clamp(16px,1.5vw,23px)!important}
#web-story :is(#wl-4,#wl-5,#wl-7) .r21-panel-gallery{display:grid!important;grid-template-columns:repeat(var(--r21-columns,3),minmax(0,1fr))!important;align-items:stretch!important;gap:clamp(10px,2vw,28px)!important;width:100%;min-width:0}
#web-story .r21-panel-gallery .r21-panel{box-sizing:border-box;min-width:0;margin:0!important;padding:clamp(12px,2vw,24px)!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:12px;background:#eee3cd;color:#37392a;border:1px solid #ac9b7c;border-radius:0!important;box-shadow:none!important}
#web-story .r21-panel-gallery .r21-panel img{display:block!important;width:auto!important;height:auto!important;max-width:min(100%,var(--r21-source-width,100%))!important;max-height:clamp(180px,30vw,320px)!important;object-fit:contain!important;object-position:center!important;filter:none!important;background:transparent!important;transform:none!important}
#web-story .r21-panel-gallery .r21-panel figcaption{width:100%;margin:0!important;padding-top:10px!important;border-top:1px solid #b8aa8c;font:400 14px/1.5 Georgia,serif!important;color:#37392a!important;opacity:1!important;overflow-wrap:anywhere}
#web-story #wl-5 .r21-panel-gallery .r21-panel{background:#e7dbc5;justify-content:flex-start}
#web-story #wl-5 .r21-panel-gallery .r21-panel img{max-height:270px!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel{background:#343d2b;color:#f1e5cf;border-color:#777c60}
#web-story #wl-7 .r21-panel-gallery .r21-panel figcaption{color:#f1e5cf!important;border-top-color:#888b70}
@media(max-width:850px){#web-story :is(#wl-4,#wl-5,#wl-7) .r21-panel-gallery{grid-template-columns:repeat(2,minmax(0,1fr))!important}#web-story #wl-4 .r21-panel-gallery .r21-panel:last-child{grid-column:1/-1}}
@media(max-width:599px){#web-story :is(#wl-4,#wl-5,#wl-7) .r21-panel-gallery{grid-template-columns:minmax(0,1fr)!important;gap:10px!important}#web-story .r21-panel-gallery .r21-panel{padding:14px!important}#web-story .r21-panel-gallery .r21-panel img{max-height:220px!important}}
</style><script id="reference-281-r21-panels-js">
(()=>{'use strict';function init(){
for(const [id,count] of [['wl-4',3],['wl-5',2],['wl-7',3]]){
const section=document.getElementById(id);if(!section)continue;
const gallery=section.querySelector(id==='wl-7'?'.atelier-campaign .atelier-tiles':'.visual-gallery');if(!gallery||gallery.classList.contains('r21-panel-gallery'))continue;
const figures=[...gallery.querySelectorAll('figure')];if(figures.length!==count)continue;
gallery.classList.add('r21-panel-gallery');gallery.style.setProperty('--r21-columns',count);
for(const figure of figures){figure.classList.add('r21-panel');const im=figure.querySelector('img');if(!im)continue;const sync=()=>{if(im.naturalWidth>0)im.style.setProperty('--r21-source-width',im.naturalWidth+'px')};if(im.complete&&im.naturalWidth>0)sync();else im.addEventListener('load',sync,{once:true});}
}
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();window.addEventListener('load',init,{once:true});})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',panels+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),multipanel_revision='281-r29-integrated-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   # Check distinct editorial layouts and original image detail on all viewports.
   for cid,count in [('wl-4',3),('wl-5',2),('wl-7',3)]:
    gallery=page.locator('#'+cid+' .r21-panel-gallery')
    assert gallery.count()==1,cid
    gallery.scroll_into_view_if_needed()
    assert gallery.locator('.r21-panel').count()==count,cid
    measurements=[]
    for card in gallery.locator('.r21-panel').all():
     im=card.locator('img')
     im.evaluate("(i)=>i.decode()")
     record=im.evaluate("(i)=>({natural:i.naturalWidth,display:i.getBoundingClientRect().width})")
     assert record['natural']>0 and record['display']>0,record
     if cid!='wl-4': assert record['display']<=record['natural']+2,record
     measurements.append(record)
     assert card.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2'),cid
    assert gallery.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2'),cid
    assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
    page.screenshot(path=f'qa-r6-{w}-r21-{cid}-panels.png')
    print('R21 panel evidence:',w,cid,measurements,flush=True)
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Product-detail responsive editorial polish. Keep the approved source image
# and copy; only improve composition, safe-area controls and modal semantics.
assert m['product_detail_revision']=='281-r12-candidate' and sha(p)==m['index_sha256']
detail_polish=r"""<style id="r13-product-detail-polish">
#r12-product-dialog{width:min(940px,calc(100% - 32px));max-height:calc(100% - 32px);max-height:calc(100dvh - 32px);overscroll-behavior:contain}
#r12-product-dialog .r12-grid{grid-template-columns:minmax(0,1.08fr) minmax(0,1fr)}
#r12-product-dialog .r12-photo{background:radial-gradient(ellipse at 49% 40%,#f3e8d0 0%,#e2d0ad 48%,#baa481 100%);border-right:1px solid #b9a787;overflow:hidden;min-height:340px}
#r12-product-dialog .r12-photo img{height:clamp(220px,34vw,440px);max-width:100%;object-fit:contain;filter:none;transform:none;animation:none}
#r12-product-dialog .r12-copy{padding:clamp(34px,4.5vw,58px)}
#r12-product-dialog .r12-close{top:max(12px,env(safe-area-inset-top));right:max(12px,env(safe-area-inset-right));border-radius:50%;display:grid;place-items:center;line-height:1}
#r12-product-dialog .r22-detail-add{display:flex;width:100%;min-height:48px;margin:0 0 8px;background:#414b34;color:#fff4df!important;letter-spacing:.015em}
#r12-product-dialog .r12-done{width:100%;min-height:48px;letter-spacing:.015em;background:transparent;color:#414b34;border:1px solid #72785b}
#r12-product-dialog .r12-done:hover{background:#e4d7be}
#r12-product-dialog .r12-note{color:#534938;line-height:1.65}
#r12-product-dialog :is(.r12-close,.r12-done):focus-visible{outline:2px solid #765331;outline-offset:3px}
html:has(#r12-product-dialog[open]){overflow:hidden}
@media(max-width:640px){
 #r12-product-dialog{width:calc(100% - 24px);max-height:calc(100% - 24px);max-height:calc(100dvh - 24px)}
 #r12-product-dialog .r12-grid{grid-template-columns:minmax(0,1fr)}
 #r12-product-dialog .r12-photo{min-height:0;padding:20px 48px;border-right:0;border-bottom:1px solid #b9a787}
 #r12-product-dialog .r12-photo img{height:clamp(156px,49vw,235px)}
 #r12-product-dialog .r12-copy{padding:24px 24px 28px}
 #r12-product-dialog h2{font-size:clamp(28px,8vw,36px);margin-bottom:12px}
 #r12-product-dialog p{font-size:14px;line-height:1.6;margin-bottom:14px}
 #r12-product-dialog .r12-note{font-size:12px}
}
@media(max-height:480px) and (orientation:landscape){
 #r12-product-dialog .r12-photo{min-height:0}
 #r12-product-dialog .r12-photo img{height:min(220px,55vh)}
 #r12-product-dialog .r12-copy{padding:24px}
}
@media(prefers-reduced-motion:reduce){#r12-product-dialog,#r12-product-dialog *{scroll-behavior:auto;animation:none!important;transition:none!important}}
</style><script id="r13-product-detail-polish-js">
(()=>{'use strict';function init(){
 const dialog=document.getElementById('r12-product-dialog');if(!dialog)return;
 const note=dialog.querySelector('.r12-note'),close=dialog.querySelector('.r12-close');
 if(note){note.id='r13-product-concept-note';dialog.setAttribute('aria-describedby',note.id)}
 if(close)close.setAttribute('autofocus','');
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init()})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'r13-product-detail-polish' not in s
p.write_text(s.replace('</body>',detail_polish+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),product_detail_polish='r13-responsive-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   # Inspect the actual product detail at every existing viewport.
   trigger=page.locator('.r12-detail-trigger')
   trigger.click()
   modal=page.locator('#r12-product-dialog')
   assert modal.is_visible()
   assert modal.get_attribute('aria-describedby')=='r13-product-concept-note'
   assert modal.locator('#r13-product-concept-note').inner_text().strip()
   assert modal.locator('.r12-close').evaluate('(e)=>document.activeElement===e')
   geometry=modal.evaluate('''(e)=>{const r=e.getBoundingClientRect(),i=e.querySelector('img'),p=i.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,iw:innerWidth,ih:innerHeight,image:[i.naturalWidth,i.naturalHeight],display:[p.width,p.height],overflow:e.scrollWidth>e.clientWidth+2}}''')
   assert geometry['x']>=0 and geometry['y']>=0 and geometry['x']+geometry['w']<=geometry['iw']+2 and geometry['y']+geometry['h']<=geometry['ih']+2,geometry
   assert not geometry['overflow'] and min(geometry['image'])>0,geometry
   assert modal.locator('.r12-done').evaluate('(e)=>e.getBoundingClientRect().height>=44')
   assert page.locator('html').evaluate('(e)=>getComputedStyle(e).overflowY')=='hidden'
   page.screenshot(path=f'qa-r6-{w}-r13-product-detail-polish.png')
   page.keyboard.press('Tab')
   assert modal.locator('.r22-detail-add').evaluate('(e)=>document.activeElement===e')
   page.keyboard.press('Tab')
   assert modal.locator('.r12-done').evaluate('(e)=>document.activeElement===e')
   page.keyboard.press('Escape')
   assert not modal.is_visible() and trigger.evaluate('(e)=>document.activeElement===e')
   print('R13 product detail geometry:',w,geometry,flush=True)
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')

# R17: the film chapter is a cinematic viewing space rather than a dense slide.
# Keep all video, audio, caption and custom playback logic unchanged.
assert sha(p)==m['index_sha256']
assert m['library_material_revision']=='281-r15-candidate'
film_editorial="""<style id="reference-281-r17-film">
#web-story #parody .vd-film{min-width:0;background:#22261e;border:1px solid #827457;box-shadow:none!important;isolation:isolate}
#web-story #parody .vd-film video{display:block;max-width:100%;object-fit:contain;background:#171a14}
#web-story #parody .v279-controls{box-sizing:border-box;min-width:0;padding:clamp(8px,1.2vw,16px)!important;gap:8px!important;background:#282e20!important;border-top:1px solid #8b8164!important}
#web-story #parody .v279-controls button{min-height:44px!important;min-width:44px!important;box-sizing:border-box;flex-shrink:0;border-radius:0!important}
#web-story #parody .v279-controls button:first-child{background:#eee3cc!important;color:#282e20!important;border:1px solid #eee3cc!important}
#web-story #parody .v279-controls button:focus-visible,#web-story #parody .v279-controls input:focus-visible{outline:2px solid #ebc78c!important;outline-offset:3px}
#web-story #parody .v279-controls input[type=range]{accent-color:#dbc59b;min-width:0}
#web-story #parody .vd-copy .web-scene-title{font-weight:400!important;letter-spacing:-.025em;line-height:1.12}
@media(max-width:599px){
#web-story #parody .v279-controls{flex-wrap:wrap!important;gap:6px!important}
#web-story #parody .v279-seek{min-width:72px!important;max-width:100%}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',film_editorial+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),film_editorial_revision='281-r17-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   # Decode and play real frames, rather than treating metadata alone as success."
assert q.count(anchor)==1
checks="""   controls=page.locator('#parody .v279-controls')
   assert controls.count()==1 and controls.is_visible()
   assert controls.evaluate('(e)=>e.scrollWidth<=e.clientWidth+2')
   buttons=controls.locator('button').evaluate_all("(nodes)=>nodes.filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(e=>({h:e.getBoundingClientRect().height,w:e.getBoundingClientRect().width}))")
   assert buttons and all(b['h']>=43 and b['w']>=43 for b in buttons),buttons
   play=controls.locator('button').first
   play.focus()
   assert play.evaluate("(e)=>document.activeElement===e")
   page.screenshot(path=f'qa-r6-{w}-r17-film-controls.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')



# Native-pixel detail repair: the legacy v180 runtime overwrites initial
# material-card image URLs. Fix that assignment, not merely the static HTML.
assert sha(p)==m['index_sha256']
native_crops={'native-label-detail.webp':'360:310:1030:455','native-pump-detail.webp':'400:280:1000:185'}
for name,crop in native_crops.items():
 target=site/'media'/name
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(asset),'-vf','crop='+crop,'-frames:v','1','-c:v','libwebp','-quality','95',str(target)],check=True)
 assert target.stat().st_size>2000
s=p.read_text(encoding='utf-8')
old="im.src='media/v180-'+d[0]+'.webp';"
assert s.count(old)==1,'Unexpected material runtime source assignment'
new="im.src=({'label-concept':'media/native-label-detail.webp','pump-concept':'media/native-pump-detail.webp'}[d[0]]||'media/v180-'+d[0]+'.webp');"
s=s.replace(old,new)
detail_style="""<style id="native-material-photographic-detail">
#web-story #art-catalogue #ac-craft .ac-gallery img[src*="native-"]{object-fit:contain!important;object-position:center!important;filter:none!important;transform:none!important;background:#302a20}
#web-story #art-catalogue #ac-craft .ac-gallery a{border-radius:0!important;box-shadow:none!important}
</style>"""
assert s.count('</body>')==1
p.write_text(s.replace('</body>',detail_style+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),native_material_revision='281-r30-native-material-candidate',native_crops={name:sha(site/'media'/name) for name in native_crops})
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   craft=page.locator('#art-catalogue #ac-craft')
   craft.scroll_into_view_if_needed()
   for file,expected in [('native-label-detail.webp',[360,310]),('native-pump-detail.webp',[400,280])]:
    im=craft.locator('img[src$='+json.dumps(file)+']')
    assert im.count()==1,craft.locator('img').evaluate_all("(nodes)=>nodes.map(n=>n.currentSrc||n.src)")
    im.evaluate("(i)=>i.decode()")
    assert im.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]")==expected
    assert im.evaluate("(i)=>getComputedStyle(i).objectFit")=='contain'
    im.locator('..').click()
    dialog=page.locator('#aesoap-material-dialog')
    assert dialog.is_visible()
    assert dialog.locator('img').evaluate("(i)=>i.src.endsWith("+json.dumps(file)+")")
    dialog.locator('.material-close').click()
   craft.scroll_into_view_if_needed()
   craft.screenshot(path=f'qa-r6-{w}-native-material-detail.png')
   data['full_visible_media_audit']=page.evaluate("""()=>Array.from(document.images).filter(i=>{const r=i.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(i).visibility!=='hidden'}).map(i=>{const r=i.getBoundingClientRect(),s=getComputedStyle(i),w=i.naturalWidth,h=i.naturalHeight,f=s.objectFit,ratio=w&&h?(f==='contain'?Math.min(r.width/w,r.height/h):Math.max(r.width/w,r.height/h)):null;return {src:(i.currentSrc||i.src).startsWith('data:')?'inline image':i.currentSrc||i.src,chapter:i.closest('section[id],article[id],div[id]')?.id||'',source:[w,h],box:[Math.round(r.width),Math.round(r.height)],fit:f,paintedScale:ratio,loaded:i.complete&&w>0}})""")
   for cid in ['ac-craft','ac-compare','ac-library','ac-finale']:
    panel=page.locator('#'+cid)
    assert panel.count()==1 and panel.is_visible()
    panel.scroll_into_view_if_needed()
    panel.screenshot(path=f'qa-r6-{w}-asset-audit-{cid}.png')
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R31: one responsive release for desktop, tablet and mobile, with explicit
# same-release content parity and legacy-link convergence.
assert sha(p)==m['index_sha256']
sync_marker=r"""<script id="r31-unified-responsive-release">
(()=>{'use strict';function sync(){const marker=document.querySelector('meta[name="aesoap-home-revision"]');if(!marker)return;const revision=marker.content,u=new URL(location.href);if(u.searchParams.get('release')!==revision){u.searchParams.set('release',revision);history.replaceState(history.state,'',u.pathname+u.search+u.hash)}document.documentElement.dataset.aesoapRelease=revision}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',sync,{once:true});else sync();window.addEventListener('pageshow',sync);})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',sync_marker+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),responsive_sync_revision='281-r31-candidate',responsive_profiles=['desktop','tablet','phone'])
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   # Compare semantic content, not pixel-identical responsive layouts.
   parity=page.evaluate('''()=>{const path=x=>new URL(x,location.href).pathname;const h=document.querySelector('meta[name=aesoap-home-revision]').content;const nodes=[...new Set(document.querySelectorAll('main section[id],#web-story section[id],#art-catalogue section[id]'))].filter(e=>e.getBoundingClientRect().height>0&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none');const film=document.querySelector('#parody .vd-film video');return {revision:h,urlRevision:new URL(location.href).searchParams.get('release'),rootRevision:document.documentElement.dataset.aesoapRelease,sections:nodes.map(e=>[e.id,e.querySelector('h1,h2,h3')?.textContent?.trim()||'']),panels:['wl-4','wl-5','wl-7'].map(id=>[id,...Array.from(document.querySelectorAll('#'+id+' .r21-panel-gallery img')).map(i=>[path(i.currentSrc||i.src),i.alt])]),products:[...document.querySelectorAll('.ac-exhibition .ac-product')].map(e=>e.textContent.trim().replace(/\\s+/g,' ')),nav:[...document.querySelectorAll('body>header nav a')].map(a=>[a.hash,a.textContent.trim()]),film:path(film.currentSrc||film.src||film.querySelector('source').src),captions:[...film.querySelectorAll('track')].map(t=>path(t.src)),templates:document.querySelectorAll('template[id^=wl-original]').length,features:[...['.r22-global-tools','.r22-page','.r22-candle-light','#r9-insect','.r21-panel-gallery','#r12-product-dialog','#r8-bag-dialog'].map(s=>[s,document.querySelectorAll(s).length])],decorative:window.__aesoapDecorativeAudit.remaining()}}''')
   assert parity['revision']==parity['urlRevision']==parity['rootRevision'],parity
   assert parity['decorative']==[] and parity['templates']==11 and len(parity['products'])==5,parity
   assert [len(x)-1 for x in parity['panels']]==[3,2,3],parity
   data['responsive_parity']=parity
   print('R31 three-device parity:',w,json.dumps(parity,ensure_ascii=False),flush=True)
"""
q=q.replace(anchor,checks+anchor)
end="  browser.close()"
assert q.count(end)==1
compare="""  assert len(out)==3 and [x['width'] for x in out]==[1440,768,390]
  signature=out[0]['responsive_parity']
  for device in out[1:]:
   actual=device['responsive_parity']
   assert actual==signature,{'width':device['width'],'different':[k for k in signature if actual.get(k)!=signature[k]]}
  # Test old deep links without losing their destination or tracking.
  for width,height in [(1440,900),(768,1024),(390,844)]:
   old=browser.new_page(viewport={'width':width,'height':height})
   old.goto(base+'?release=281-r1&utm_source=sync#wl-4',wait_until='load')
   old.wait_for_function("(rev)=>document.documentElement.dataset.aesoapRelease===rev&&new URLSearchParams(location.search).get('release')===rev",arg=signature['revision'])
   assert old.evaluate("()=>location.hash==='#wl-4'&&new URLSearchParams(location.search).get('utm_source')==='sync'")
   assert old.locator('#wl-4 .r21-panel-gallery').count()==1
   old.close()
  print('R31 identical semantic content and legacy-link convergence across all three viewports',flush=True)
"""
q=q.replace(end,compare+end)
qa.write_text(q,encoding='utf-8')


# Classroom presenter correction: Minji Jung requested the brand introduction
# immediately BEFORE her Women's Library opening. Preserve the original slide
# identifiers, original slide templates, speaker, wording, images and film.
assert sha(p)==m['index_sha256']
s=p.read_text(encoding='utf-8')
def classroom_section(id):
    matches=list(re.finditer(r'<section\b[^>]*\bid="'+re.escape(id)+r'"[^>]*>[\s\S]*?</section>',s))
    assert len(matches)==1,(id,len(matches))
    return matches[0]
library=classroom_section('wl-1');brand=classroom_section('wl-2')
assert library.end()<=brand.start() and not s[library.end():brand.start()].strip()
assert 'Minji Jung' in library.group() and 'Minji Jung' in brand.group()
# Move existing sections, not clones: preserve anchor IDs, original-slide
# lookup and every child. The original durations remain the same.
lib=library.group();br=brand.group()
assert 'data-run-start="240"' in lib and 'data-run-start="252"' in br
lib=lib.replace('data-run-start="240"','data-run-start="272"',1)
br=br.replace('data-run-start="252"','data-run-start="240"',1)
lib=lib.replace('WOMEN’S LIBRARY / 01','WOMEN’S LIBRARY / 02',1)
br=br.replace('WOMEN’S LIBRARY / 02','WOMEN’S LIBRARY / 01',1)
s=s[:library.start()]+br+s[library.end():brand.start()]+lib+s[brand.end():]
# Keep original deep links intact, but chapter-group entry now starts at brand.
s=s.replace('href="#wl-1">Women’s Library','href="#wl-2">Women’s Library')
s=s.replace('href="#wl-1"><small>02 / THE LIBRARY','href="#wl-2"><small>02 / THE LIBRARY')
for chapter in range(1,7):
    s=s.replace("'wl-"+str(chapter)+"':'#wl-1'","'wl-"+str(chapter)+"':'#wl-2'")
s=s.replace("'wl-1':'01 / THE WOMEN’S LIBRARY'","'wl-1':'02 / THE WOMEN’S LIBRARY'")
s=s.replace("'wl-2':'02 / THE BRAND'","'wl-2':'01 / THE BRAND'")
# Reconcile any later generated navigation and visible section labels.
order_fix=r"""<script id="classroom-minji-order">
(()=>{'use strict';function apply(){const b=document.getElementById('wl-2'),l=document.getElementById('wl-1');if(!b||!l||b.parentElement!==l.parentElement)return;if(b.nextElementSibling!==l)l.before(b);for(const a of document.querySelectorAll('body > header nav a[href="#wl-1"],.opening-chapters a[href="#wl-1"]'))a.href='#wl-2';const label=b.querySelector('.visual-eyebrow');if(label&&/02\s*\/\s*THE BRAND/i.test(label.textContent))label.textContent=label.textContent.replace(/02\s*\/\s*THE BRAND/i,'01 / THE BRAND');document.documentElement.dataset.classroomOrder='brand-library';}apply();if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',apply,{once:true});window.addEventListener('pageshow',apply);})();
</script>"""
assert s.count('</body>')==1
s=s.replace('</body>',order_fix+'</body>')
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),classroom_order_revision='minji-brand-before-library',classroom_order=['wl-2','wl-1','wl-3'])
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
classroom_gate="""   assert page.evaluate("()=>{const b=document.getElementById('wl-2'),l=document.getElementById('wl-1');return b.nextElementSibling===l&&l.nextElementSibling?.id==='wl-3'&&b.dataset.speaker==='Minji Jung'&&l.dataset.speaker==='Minji Jung'}")
   assert page.locator('template[id^=wl-original]').count()==11
   for cid in ['wl-2','wl-1']:
    chapter=page.locator('#'+cid)
    assert chapter.is_visible()
    chapter.scroll_into_view_if_needed()
    page.screenshot(path=f'qa-r6-{w}-classroom-{cid}.png')
   print('Classroom order verified:',w,'Aesop brand -> The Women’s Library -> initiative',flush=True)
"""
q=q.replace(anchor,classroom_gate+anchor)
qa.write_text(q,encoding='utf-8')


# Keep the optional presentation mode in the same classroom order as the
# responsive website. It has its own legacy slide sequence; the original
# v272 slide content lookup remains keyed by original slide number.
assert sha(p)==m['index_sha256'] and m['classroom_order_revision']=='minji-brand-before-library'
s=p.read_text(encoding='utf-8')
deck=re.search(r'const slides=(\[\{"src": "intro"[\s\S]*?\}\]), \$=id=>document\.getElementById\(id\), root=\$\(',s)
assert deck,'Expected independent presentation slide sequence'
slides=json.loads(deck.group(1))
li=next(i for i,d in enumerate(slides) if d['src']=='wl-1')
bi=next(i for i,d in enumerate(slides) if d['src']=='wl-2')
assert bi==li+1 and slides[li]['start']==240 and slides[bi]['start']==252
lib=slides[li];brand=slides[bi]
assert lib['who']==brand['who']=='Minji Jung'
# Original source IDs, images, original slide index and durations stay intact.
lib['start']=240+brand['dur'];brand['start']=240
lib['k']='09 / WOMEN’S LIBRARY';brand['k']='08 / THE BRAND'
slides[li:bi+1]=[brand,lib]
assert slides[bi+1]['start']==lib['start']+lib['dur']
s=s[:deck.start(1)]+json.dumps(slides,ensure_ascii=False)+s[deck.end(1):]
# Update generated chapter shortcuts, including the opening rail, but do not
# redirect links meant to open the specific original Women’s Library slide.
s=s.replace("['wl-1','Chapter II / The Women’s Library']","['wl-2','Chapter II / The Women’s Library']")
s=s.replace("['wl-1','Women’s Library'],['wl-11','Our story']","['wl-2','Women’s Library'],['wl-11','Our story']")
s=s.replace("['#wl-1','Women’s Library']","['#wl-2','Women’s Library']")
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),classroom_presentation_revision='minji-brand-before-library-both-modes',classroom_presentation_starts={'wl-2':240,'wl-1':272,'wl-3':284})
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
extra="""   # Inspect actual delivered source as well as the rendered DOM so the
   # optional presentation sequence cannot silently retain the previous order.
   sequence=page.evaluate('''()=>{const script=[...document.scripts].find(s=>s.textContent.includes('const slides=[{"src": "intro"'));if(!script)return null;const match=script.textContent.match(/const slides=(\\[\\{"src": "intro"[\\s\\S]*?\\}\\]), \\$=id=>document\\.getElementById\\(id\\), root=\\$\\(/);return match?JSON.parse(match[1]).filter(d=>['wl-1','wl-2','wl-3'].includes(d.src)).map(d=>[d.src,d.start,d.dur,d.who]):null}''')
   assert sequence==[['wl-2',240,32,'Minji Jung'],['wl-1',272,12,'Minji Jung'],['wl-3',284,55,'Minji Jung']],sequence
   assert page.evaluate("()=>document.getElementById('wl-2').nextElementSibling===document.getElementById('wl-1')")
   data['classroom_sequence']=sequence
"""
q=q.replace(anchor,extra+anchor)
qa.write_text(q,encoding='utf-8')


# Reader realism: a restrained, photo-registered reflected-light pass.
# This is the original reader's actual pixel texture, never a new face or
# simulated hand performance. Keep the lens depth of field and skin texture.
assert sha(p)==m['index_sha256']
assert m['reading_visible_revision']=='281-r22-candidate'
reader=r"""<style id="r24-natural-reader-light">
#art-catalogue .r8-scene .r24-reader-receiver{pointer-events:none;opacity:.26;animation:r24-bounced-daylight 16s ease-in-out infinite alternate;animation-play-state:paused}
#art-catalogue .ac-hero[data-r7-active=true]:not([data-r8-paused=true]) .r24-reader-receiver{animation-play-state:running}
@keyframes r24-bounced-daylight{0%{opacity:.20}43%{opacity:.35}100%{opacity:.52}}
@media(prefers-reduced-motion:reduce){#art-catalogue .r24-reader-receiver{animation:none!important;opacity:.30}}
</style><script id="r24-natural-reader-light-js">
(()=>{'use strict';function init(){
 const hero=document.querySelector('#art-catalogue .ac-hero'),scene=hero?.querySelector('.r8-scene'),photo=hero?.querySelector('.r7-frame .ac-concept-scene');
 if(!scene||!photo||scene.querySelector('.r24-reader-receiver'))return;
 const defs=scene.querySelector('defs'),ns='http://www.w3.org/2000/svg';
 // Measured against the original 1672x941 photograph, not screen coordinates.
 // Hair rim, cheek and sweater receive a gentle local lift; the label,
 // foreground candle and book edges retain their original photographed pixels.
 defs.insertAdjacentHTML('beforeend','<radialGradient id="r24-reader-soft"><stop stop-color="white"/><stop offset=".60" stop-color="white" stop-opacity=".84"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient><mask id="r24-reader-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941"><rect width="1672" height="941" fill="black"/><g fill="url(#r24-reader-soft)"><ellipse cx="732" cy="535" rx="48" ry="66" transform="rotate(12 732 535)"/><ellipse cx="697" cy="654" rx="79" ry="81" transform="rotate(-17 697 654)"/><ellipse cx="782" cy="697" rx="51" ry="29" transform="rotate(-17 782 697)"/></g></mask><filter id="r24-reader-exposure" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="gamma" amplitude="1" exponent=".91" offset="0"/><feFuncG type="gamma" amplitude="1" exponent=".94" offset="0"/><feFuncB type="gamma" amplitude="1" exponent=".96" offset="0"/></feComponentTransfer></filter>');
 const receiver=document.createElementNS(ns,'image');receiver.setAttribute('href',photo.getAttribute('src'));receiver.setAttribute('width','1672');receiver.setAttribute('height','941');receiver.setAttribute('mask','url(#r24-reader-mask)');receiver.setAttribute('filter','url(#r24-reader-exposure)');receiver.setAttribute('class','r24-reader-receiver');receiver.setAttribute('aria-hidden','true');
 const paper=scene.querySelector('.r22-page');
 if(paper)paper.before(receiver);else scene.append(receiver);
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',reader+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),reader_light_revision='r24-local-photographic-receiver',reader_asset_status='original 1672x941 plate; no new face resolution or real hand performance claimed')
r.write_text(json.dumps(m,indent=2)+'\n')
# Extract a native-pixel portrait study for real visual inspection. No
# upscaling or sharpening is used to imply nonexistent photographic detail.
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(site/'media/home-reading-plate-r7.webp'),'-vf','crop=420:350:560:440','-frames:v','1','qa-r6-r24-reader-native-crop.png'],check=True)
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='true'")
   receiver=hero.locator('.r24-reader-receiver')
   assert receiver.count()==1
   assert receiver.get_attribute('href')=='media/home-reading-plate-r7.webp'
   assert receiver.get_attribute('mask')=='url(#r24-reader-mask)'
   state=receiver.evaluate('''(e)=>{const a=e.getAnimations()[0];a.pause();a.currentTime=0;const x=Number(getComputedStyle(e).opacity);a.currentTime=16000;const y=Number(getComputedStyle(e).opacity);return [x,y]}''')
   assert state[1]-state[0]>.25,state
   if w>=1050:
    hero.evaluate("e=>{e.__readerAnimations=e.getAnimations({subtree:true}).map(a=>[a,a.playState]);for(const [a] of e.__readerAnimations)a.pause()}")
    receiver.evaluate("(e)=>e.getAnimations()[0].currentTime=0")
    page.screenshot(path=f'qa-r6-{w}-r24-reader-soft.png')
    receiver.evaluate("(e)=>e.getAnimations()[0].currentTime=16000")
    page.screenshot(path=f'qa-r6-{w}-r24-reader-lit.png')
    hero.evaluate("e=>{for(const [a,s] of e.__readerAnimations)if(s==='running')a.play();delete e.__readerAnimations}")
   receiver.evaluate("(e)=>e.getAnimations()[0].play()")
   page.locator('#wl-11').scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='false'")
   assert receiver.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
   hero.scroll_into_view_if_needed()
   print('Original reader light receiver:',w,state,flush=True)
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')


# Desktop-first composition: keep the original woman, book and bottle unobscured.
# The reference plate's reader begins at about x=600/1672; keep copy in its
# dark left-hand negative space, rather than scaling the whole photo or face.
assert sha(p)==m['index_sha256']
desktop=r"""<style id="r20-desktop-reading-composition">
@media(min-width:1050px){
#web-story #art-catalogue .ac-hero .ac-copy{width:min(34%,570px)!important;max-width:570px!important;padding:clamp(54px,10vh,120px) 0 92px 5.5%!important}
#web-story #art-catalogue .ac-hero .ac-copy h1{font-size:clamp(42px,4.5vw,79px)!important;line-height:1.04!important;letter-spacing:-.04em!important;max-width:10ch!important}
#web-story #art-catalogue .ac-hero .ac-deck{font-size:clamp(17px,1.5vw,25px)!important;max-width:23ch!important;margin-bottom:22px!important}
#web-story #art-catalogue .ac-hero:before{background:linear-gradient(90deg,#17130db3 0%,#17130d65 22%,#17130d16 35%,transparent 48%),linear-gradient(0deg,#18150f59,transparent 16%)!important}
#web-story #art-catalogue .ac-hero .r8-actions{gap:8px!important;align-items:flex-start}
#web-story #art-catalogue .ac-hero .r8-actions :is(a,button){white-space:normal;text-align:left;min-height:44px}
#web-story #art-catalogue .ac-hero .ac-rail{left:5.5%!important;right:5.5%!important;gap:12px 26px!important}
#web-story #art-catalogue #ac-library .r20-reading-study{grid-template-columns:minmax(0,1.75fr) minmax(0,.7fr);padding:clamp(20px,3vw,52px);gap:clamp(24px,4vw,72px)}
#web-story #art-catalogue #ac-library .r20-reading-study svg{max-height:600px;object-fit:contain}
}
@media(min-width:1050px) and (max-height:700px){
#web-story #art-catalogue .ac-hero .ac-copy{padding-top:35px!important;padding-bottom:80px!important}
#web-story #art-catalogue .ac-hero .ac-copy h1{font-size:clamp(39px,3.8vw,64px)!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'r20-desktop-reading-composition' not in s
p.write_text(s.replace('</body>',desktop+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),desktop_composition_revision='r20-reader-desktop-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   if w>=1050:
    hero.scroll_into_view_if_needed()
    result=hero.evaluate('''(e)=>{const p=e.querySelector('.r7-frame').getBoundingClientRect(),c=e.querySelector('.ac-copy'),h=c.querySelector('h1').getBoundingClientRect(),d=c.querySelector('.ac-deck').getBoundingClientRect(),a=e.querySelector('.r8-actions').getBoundingClientRect();return {plateWidth:p.width,plateHeight:p.height,readerX:p.left+p.width*600/1672,bookX:p.left+p.width*760/1672,copyRight:Math.max(h.right,d.right,a.right),copyTop:h.top,copyBottom:a.bottom,heroBottom:e.getBoundingClientRect().bottom}}''')
    assert result['copyRight']<result['bookX'],result
    assert result['copyBottom']<=result['heroBottom']-35,result
    assert abs(result['plateWidth']/result['plateHeight']-1672/941)<.03,result
    print('Desktop reader and copy clearance:',w,result,flush=True)
    page.screenshot(path=f'qa-r6-{w}-r20-desktop-reader.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Women's Library editorial de-duplication, based on the actual deployed
# archive inspection. Each chapter has a different purpose, not another
# camera crop of the same woman. Retain the original film and all templates.
assert sha(p)==m['index_sha256']
for name in ['v24-library.jpg','v24-closing.jpg','v25-access.jpg','v25-reading.jpg','91a6dc0311bd20d8dfae.jpg']:
 assert (site/'media'/name).is_file(),name
library_editorial=r"""<style id="r25-library-distinct-editorial">
#web-story #art-catalogue #ac-library .ac-editorial img{display:none!important}
#web-story #art-catalogue #ac-library .ac-editorial{display:flex!important;flex-direction:column;justify-content:center;min-height:0!important}
#web-story #art-catalogue #ac-library .ac-library-set{display:none!important}
#web-story #art-catalogue #ac-library .r20-reading-study{margin:0!important;border-top:0!important}
#web-story #art-catalogue #ac-library .ac-cinema-light,#web-story #art-catalogue #ac-library>.r11-leaf-shadow,#web-story .r25-library-panel .r11-leaf-shadow,#web-story .r25-library-panel .director-exhibit-layer{display:none!important}
#web-story .r25-library-panel :is(.atelier-visual,.atelier-visual img,.visual-gallery figure,.visual-gallery img,.atelier-tile-image,.atelier-tile-image img){animation:none!important;transform:none!important;transition:none!important;opacity:1!important;filter:none!important}
#web-story .r25-library-panel .atelier-visual img{object-fit:contain!important;background:#25281e}
#web-story .r25-library-panel .visual-gallery img{object-fit:contain!important}
#web-story .r25-library-panel :is(.director-material-layer,.ritual-art,.ac-cinema-light,.dir-exhibit-layer){display:none!important}
#web-story #wl-11.r25-library-panel .atelier-visual{background:#292c21}
#web-story #wl-11.r25-library-panel .atelier-visual img{max-height:460px!important;object-fit:contain!important}
#web-story #wl-11.r25-library-panel .atelier-visual::before,#web-story #wl-11.r25-library-panel .atelier-visual::after{animation:none!important;transform:none!important}
</style><script id="r25-library-distinct-editorial-js">
(()=>{'use strict';function init(){
 const lib=document.getElementById('ac-library'),op=document.getElementById('wl-1'),end=document.getElementById('wl-11');
 if(!lib||!op||!end||!document.body.classList.contains('atelier-realized')||!lib.querySelector('.r20-reading-study'))return false;
 if(lib.dataset.r25Editorial)return true;
 const first=op.querySelector('.atelier-visual img'),last=end.querySelector('.atelier-visual img');
 if(!first||!last)return false;
 // The original low-resolution portrait is preserved in the archived assets,
 // but the only active reader scene is the dedicated reading study.
 const old=lib.querySelector('.ac-editorial img');if(old){old.hidden=true;old.setAttribute('aria-hidden','true')}
 // Opening: interior architecture; conclusion: distinct vase and books still.
 // All other campaign photographs, credits and group narratives stay intact.
 first.src='media/v24-library.jpg';first.removeAttribute('srcset');first.alt='Concept library interior with bookshelves and warm window light';
 last.src='media/v24-closing.jpg';last.removeAttribute('srcset');last.alt='Concept still life of books, a ceramic vase and warm stone';
 for(let i=1;i<=11;i++){const el=document.getElementById('wl-'+i);if(el){el.classList.add('r25-library-panel');el.dataset.r25Editorial='distinct-content';}}
 // Suppress only inherited duplicate decorative motion, not the reading
 // study itself or the actual commercial. No duplicate video is substituted.
 lib.dataset.r25Editorial='single-reader-study';return true;
}
if(!init()){const ob=new MutationObserver(()=>{if(init())ob.disconnect()});ob.observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});}
})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1 and 'r25-library-distinct-editorial' not in s
p.write_text(s.replace('</body>',library_editorial+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),library_editorial_revision='r25-distinct-content-candidate',library_editorial_scope='one dedicated reader scene, distinct opening and closing artwork, original campaign content retained')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   page.wait_for_function("()=>document.querySelector('#ac-library').dataset.r25Editorial==='single-reader-study'")
   library=page.locator('#ac-library')
   assert library.locator('.ac-editorial img').count()==1 and not library.locator('.ac-editorial img').is_visible()
   assert library.locator('.r20-reading-study').count()==1
   assert not library.locator('.ac-library-set').is_visible()
   assert page.locator('.r25-library-panel').count()==11
   opening=page.locator('#wl-1 .atelier-visual img')
   ending=page.locator('#wl-11 .atelier-visual img')
   assert opening.get_attribute('src')=='media/v24-library.jpg'
   assert ending.get_attribute('src')=='media/v24-closing.jpg'
   for section in ['ac-library','wl-1','wl-3','wl-4','wl-7','wl-11']:
    el=page.locator('#'+section)
    el.scroll_into_view_if_needed()
    for im in el.locator('img:visible').all():
     im.evaluate("(i)=>{i.loading='eager';return i.decode()}")
     assert im.evaluate("(i)=>i.naturalWidth>0")
    assert el.locator('.atelier-visual img:visible').count()<=1
    assert el.locator('h1,h2,h3').count()>0 and el.inner_text().strip()
    page.screenshot(path=f'qa-r6-{w}-r25-distinct-{section}.png')
   assert page.locator('template[id^=wl-original]').count()==11
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# The redesigned library intentionally has no repeated background movement.
# Keep the actual motion requirements for the unrelated original chapters.
q=qa.read_text(encoding='utf-8')
old="    assert before!=after,(cid,before,after)"
assert q.count(old)==1
q=q.replace(old,"    if cid=='wl-11':\n     assert leaf.evaluate('(e)=>getComputedStyle(e).display')=='none'\n     assert before==after=='none',(cid,before,after)\n    else:\n     assert before!=after,(cid,before,after)")
qa.write_text(q,encoding='utf-8')


# R30: resolve the residual empty-card and small-image composition identified
# in the real R25 desktop screenshot, retaining the original proposal copy.
assert sha(p)==m['index_sha256']
layout=r"""<style id="r30-library-desktop-composition">
#web-story #art-catalogue #ac-library{background:#292f22!important}
#web-story #art-catalogue #ac-library:before,#web-story #art-catalogue #ac-library:after{background:none!important}
#web-story #art-catalogue #ac-library .ac-editorial{background:transparent!important;border:0!important;padding:0!important;box-shadow:none!important}
#web-story #art-catalogue #ac-library .ac-editorial>div{padding:0!important}
#web-story #art-catalogue #ac-library .ac-editorial p:not(.ac-kicker){font:400 clamp(15px,1.15vw,18px)/1.55 Georgia,serif!important;color:#efe3ce!important}
#web-story #art-catalogue #ac-library .ac-editorial .ac-kicker{font:500 11px/1.4 Arial,sans-serif!important;letter-spacing:.12em}
#web-story #art-catalogue #ac-library .ac-editorial a{font:600 12px/1.5 Arial,sans-serif!important;display:inline-flex;align-items:center;min-height:44px}
#web-story #art-catalogue #ac-library .r20-reading-study{background:transparent!important;min-width:0!important;padding:0!important;border:0!important}
#web-story #art-catalogue #ac-library .r20-reading-study svg{width:100%;max-height:none!important;height:auto;display:block;object-fit:contain;border:0!important}
#web-story #art-catalogue #ac-library .r20-reading-study figcaption{font:400 16px/1.45 Georgia,serif!important;max-width:none!important;color:#f0dfbf}
@media(min-width:1050px){
#web-story #art-catalogue #ac-library{display:grid!important;grid-template-columns:minmax(0,.78fr) minmax(0,1.22fr)!important;grid-template-rows:auto auto!important;gap:24px clamp(32px,5vw,86px)!important;padding:clamp(44px,6vw,100px) 7%!important;align-items:start!important}
#web-story #art-catalogue #ac-library .ac-bandcopy{grid-column:1!important;grid-row:1!important;align-self:end!important;position:relative!important;width:auto!important;max-width:none!important}
#web-story #art-catalogue #ac-library .ac-bandcopy h2{font-size:clamp(40px,4.1vw,70px)!important;max-width:12ch}
#web-story #art-catalogue #ac-library .ac-bandcopy p{font-size:clamp(16px,1.25vw,20px)!important;line-height:1.55!important}
#web-story #art-catalogue #ac-library .ac-editorial{grid-column:1!important;grid-row:2!important;align-self:start!important;max-width:38ch}
#web-story #art-catalogue #ac-library .r20-reading-study{grid-column:2!important;grid-row:1/3!important;display:flex!important;flex-direction:column;gap:14px!important;align-self:center!important}
}
@media(max-width:1049px){
#web-story #art-catalogue #ac-library .r20-reading-study{padding-top:18px!important}
}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',layout+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),library_layout_revision='r30-two-column-editorial-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   library=page.locator('#ac-library')
   library.scroll_into_view_if_needed()
   if w>=1050:
    bounds=library.evaluate('''(e)=>{const box=s=>{const r=e.querySelector(s).getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,right:r.right,bottom:r.bottom}};return {title:box('.ac-bandcopy'),copy:box('.ac-editorial'),photo:box('.r20-reading-study svg'),caption:box('.r20-reading-study figcaption')}}''')
    assert bounds['photo']['w']>=w*.34,bounds
    assert bounds['title']['right']<bounds['photo']['x'] and bounds['copy']['right']<bounds['photo']['x'],bounds
    assert bounds['caption']['y']>=bounds['photo']['bottom']-1,bounds
    assert library.locator('.ac-editorial p:not(.ac-kicker)').first.evaluate('(e)=>parseFloat(getComputedStyle(e).fontSize)')>=15
    print('R30 actual Library editorial geometry:',w,bounds,flush=True)
   page.screenshot(path=f'qa-r6-{w}-r30-library-editorial.png')
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Preserve direct links to individual slides, but every chapter-entry CTA
# and the film-to-library transition must begin with Minji's brand section.
assert sha(p)==m['index_sha256'] and m['classroom_presentation_revision']=='minji-brand-before-library-both-modes'
s=p.read_text(encoding='utf-8')
old="const next=mk('a','','Continue to the Women’s Library →');next.href='#wl-1';"
new="const next=mk('a','','Continue to the Women’s Library →');next.href='#wl-2';"
assert s.count(old)==1
s=s.replace(old,new)
old="document.getElementById('wl-1')?.scrollIntoView({block:'start',behavior:'instant'});try{history.replaceState(null,'','#wl-1')}"
new="document.getElementById('wl-2')?.scrollIntoView({block:'start',behavior:'instant'});try{history.replaceState(history.state,'','#wl-2')}"
assert s.count(old)==1
s=s.replace(old,new)
# Reconcile the catalogue CTA in the original HTML string. Its original
# link remains a native hash link, not a fabricated slide or extra section.
# The catalogue is assembled dynamically and may already use the corrected
# destination. Scope the idempotent repair to library-entry link text.
library_entry=r"""(<a\b[^>]*\bhref=["'])(#wl-1)(["'][^>]*>\s*Explore the library\b)"""
s=re.sub(library_entry,lambda x:x.group(1)+'#wl-2'+x.group(3),s,flags=re.I)
# Run after all DOM builders so the existing CTA is repaired even when its
# markup originated inside a JavaScript string or was built using DOM APIs.
entry_bridge=r"""<script id="classroom-library-entry-bridge">
(()=>{'use strict';function sync(){for(const a of document.querySelectorAll('#ac-library a, #art-catalogue .ac-rail a, body > header nav a, #parody a')){const label=a.textContent.trim().toLowerCase().replaceAll('’',"'");if(a.hash==='#wl-1'&&['explore the library',"continue to the women's library","women's library",'library'].some(x=>label===x||label.startsWith(x+' ')))a.setAttribute('href','#wl-2')}}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',sync,{once:true});else sync();window.addEventListener('pageshow',sync);window.addEventListener('load',sync,{once:true});new MutationObserver(sync).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['href']});})();
</script>"""
assert s.count('</body>')==1
s=s.replace('</body>',entry_bridge+'</body>')
# The existing responsive header's active-section label map needs the same
# target as its updated link, not the legacy slide ID.
s=s.replace("'#wl-1':'Library'","'#wl-2':'Library'")
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),classroom_navigation_revision='brand-first-all-chapter-entry-ctas')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
gate="""   # Test the actual film bridge click and chapter destination, not just href.
   film_bridge=page.get_by_role('link',name='Continue to the Women’s Library →',exact=True)
   assert film_bridge.count()==1
   assert film_bridge.get_attribute('href')=='#wl-2'
   film_bridge.scroll_into_view_if_needed()
   film_bridge.click()
   page.wait_for_function("()=>location.hash==='#wl-2'")
   assert page.evaluate("()=>{const e=document.getElementById('wl-2'),r=e.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}")
   library_links=page.locator('#ac-library a').evaluate_all("(aa)=>aa.filter(a=>/^explore the library/i.test(a.textContent.trim())).map(a=>a.hash)")
   assert library_links and all(x=='#wl-2' for x in library_links),library_links
   assert page.evaluate("()=>document.getElementById('wl-2').nextElementSibling===document.getElementById('wl-1')")
   data['classroom_film_bridge']='wl-2'
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')


# R32: first-paint barrier before ANY legacy body markup is parsed.
# Never reveal the outdated composition while the current DOM is assembled.
# On genuine initialization failure show a retry state, not old content.
assert sha(p)==m['index_sha256']
first_paint=r"""<style id="r32-critical-first-paint">
html[data-aesoap-boot="pending"],html[data-aesoap-boot="failed"]{background:#211b12!important;min-height:100%;color-scheme:dark}
html[data-aesoap-boot="pending"] body{opacity:0!important;pointer-events:none!important;transition:none!important;animation:none!important}
html[data-aesoap-boot="pending"][data-aesoap-preview="ready"]::before{content:"";position:fixed;inset:0;z-index:2147483646;pointer-events:none;background:#211b12 url("media/home-reading-plate-r7.webp") center/cover no-repeat}
@media(max-width:599px){html[data-aesoap-boot="pending"][data-aesoap-preview="ready"]::before{background-position:center 24%;background-size:100% auto}}
html[data-aesoap-boot="failed"] body{background:#211b12!important;color:#f6e9d1!important}
html[data-aesoap-boot="failed"] body>*:not(#r32-retry){display:none!important}
#r32-retry{display:grid;min-height:100svh;place-content:center;justify-items:center;text-align:center;padding:24px;box-sizing:border-box;font:18px/1.5 Georgia,serif;gap:18px}
#r32-retry a{color:#f6e9d1;border:1px solid #958367;padding:12px 22px;text-decoration:none}
</style><link rel="preload" as="image" href="media/home-reading-plate-r7.webp" fetchpriority="high"><script id="r32-first-paint-head">
(()=>{'use strict';const root=document.documentElement;root.dataset.aesoapBoot='pending';root.dataset.aesoapOpening='still';const start=performance.now();window.__aesoapBoot={start,ready:null,reason:null};const preview=new Image();preview.fetchPriority='high';preview.src='media/home-reading-plate-r7.webp';const showPreview=()=>{if(root.dataset.aesoapBoot==='pending'&&preview.naturalWidth>=1600)root.dataset.aesoapPreview='ready'};if(preview.decode)preview.decode().then(showPreview,()=>{});else preview.addEventListener('load',showPreview,{once:true});const fail=reason=>{if(root.dataset.aesoapBoot!=='pending')return;root.dataset.aesoapBoot='failed';window.__aesoapBoot.reason=reason;if(!document.body)return;const fallback=document.createElement('section');fallback.id='r32-retry';fallback.setAttribute('role','status');const h=document.createElement('h1');h.textContent='Aesoap';const p=document.createElement('p');p.textContent='The latest experience could not load.';const a=document.createElement('a');a.href=location.href;a.textContent='Reload';fallback.append(h,p,a);document.body.append(fallback);};const timer=setTimeout(()=>fail('initialization timeout'),15000);function ready(){if(root.dataset.aesoapBoot!=='pending')return;const check=()=>{if(root.dataset.aesoapBoot!=='pending')return;const hero=document.querySelector('#art-catalogue .ac-hero'),photo=hero?.querySelector('.r7-frame .ac-concept-scene');const valid=!!(photo&&photo.naturalWidth>=1600&&hero.querySelector('.r8-scene')&&hero.querySelector('.r22-page')&&document.querySelector('.r20-reading-study .r22-page')&&document.querySelector('body > header .r22-global-tools')&&document.querySelectorAll('.r21-panel-gallery').length===3&&window.__aesoapDecorativeAudit?.remaining().length===0);if(!valid){setTimeout(check,50);return;}const reveal=()=>requestAnimationFrame(()=>{if(root.dataset.aesoapBoot!=='pending')return;clearTimeout(timer);window.__aesoapBoot.ready=performance.now();root.dataset.aesoapBoot='ready';});if(photo.decode)photo.decode().then(reveal,()=>setTimeout(check,100));else reveal();};check();}document.addEventListener('DOMContentLoaded',()=>queueMicrotask(ready),{once:true});})();
</script>"""
s=p.read_text(encoding='utf-8')
head=re.search(r'<head\b[^>]*>',s,re.I);assert head and s.count('id="r32-first-paint-head"')==0
s=s[:head.end()]+first_paint+s[head.end():]
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),first_paint_revision='281-r34-current-photo-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor=" def log_message(self,*args): pass"
assert q.count(anchor)==1
server_probe=""" def do_GET(self):
  if 'r32slow=1' not in self.path:
   return super().do_GET()
  import time
  raw=(site/'index.html').read_bytes()
  split=raw.index(b'<script id="reference-281-r7-home-js">')
  self.send_response(200)
  self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Length',str(len(raw)))
  self.send_header('Cache-Control','no-store')
  self.end_headers()
  self.wfile.write(raw[:split]);self.wfile.flush()
  time.sleep(4)
  try:self.wfile.write(raw[split:]);self.wfile.flush()
  except (BrokenPipeError,ConnectionResetError):pass
"""
q=q.replace(anchor,anchor+'\n'+server_probe)
anchor="  browser.close()"
assert q.count(anchor)==1
probe="""  # Deliberately stream legacy HTML first and hold back the upgrade script.
  # A screenshot during that interval must be pure new-brand background.
  import subprocess
  for w,h in [(1440,900),(768,1024),(390,844)]:
   probe=browser.new_page(viewport={'width':w,'height':h})
   errs=[];probe.on('pageerror',lambda e:errs.append(str(e)))
   probe.goto(base+'?r32slow=1#intro',wait_until='commit')
   probe.wait_for_function("()=>document.body&&document.documentElement.dataset.aesoapBoot==='pending'")
   assert probe.evaluate("()=>getComputedStyle(document.body).opacity")== '0'
   probe.wait_for_function("()=>document.documentElement.dataset.aesoapPreview==='ready'",timeout=2500)
   during=f'qa-r6-{w}-r32-before-init.png'
   # Capture the compositor directly; Playwright screenshot waits for fonts.
   import base64
   cdp=probe.context.new_cdp_session(probe)
   capture=cdp.send('Page.captureScreenshot',{'format':'png','fromSurface':True,'captureBeyondViewport':False})
   Path(during).write_bytes(base64.b64decode(capture['data']))
   assert probe.evaluate("()=>document.documentElement.dataset.aesoapBoot")== 'pending'
   # The safe first frame may be the new approved photo, never the legacy DOM.
   # Compare the compositor to a second frame with the entire legacy body
   # made invisible; the pixels must be identical.
   preview=probe.evaluate("()=>document.documentElement.dataset.aesoapPreview||'loading'")
   probe.evaluate("()=>document.body.style.setProperty('visibility','hidden','important')")
   reference=f'qa-r6-{w}-r34-safe-reference.png'
   capture=cdp.send('Page.captureScreenshot',{'format':'png','fromSurface':True,'captureBeyondViewport':False})
   Path(reference).write_bytes(base64.b64decode(capture['data']))
   assert probe.evaluate("()=>document.documentElement.dataset.aesoapBoot")== 'pending'
   assert probe.evaluate("()=>document.documentElement.dataset.aesoapPreview||'loading'")==preview
   probe.evaluate("()=>document.body.style.removeProperty('visibility')")
   cdp.detach()
   pixels=subprocess.check_output(['ffmpeg','-v','error','-i',during,'-f','rawvideo','-pix_fmt','rgb24','-'])
   ref=subprocess.check_output(['ffmpeg','-v','error','-i',reference,'-f','rawvideo','-pix_fmt','rgb24','-'])
   assert len(pixels)==len(ref)
   ratio=sum(pixels[i:i+3]==ref[i:i+3] for i in range(0,len(pixels),3))/(len(pixels)//3)
   assert ratio>.99,(w,ratio,preview)
   if preview=='ready':
    pure=sum(pixels[i:i+3]==bytes([33,27,18]) for i in range(0,len(pixels),3))/(len(pixels)//3)
    assert pure<.90,(w,pure)
   print('R34 approved preview parity:',w,preview,ratio,flush=True)
   probe.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'",timeout=16000)
   assert probe.evaluate("()=>getComputedStyle(document.body).opacity")=='1'
   assert probe.locator('.r7-frame .ac-concept-scene').evaluate("(i)=>i.naturalWidth>=1600")
   assert probe.evaluate("()=>window.__aesoapDecorativeAudit.remaining().length===0")
   probe.screenshot(path=f'qa-r6-{w}-r32-after-init.png')
   assert errs==[],errs
   print('R32 slow-stream first-paint coverage:',w,ratio,probe.evaluate("()=>window.__aesoapBoot.ready-window.__aesoapBoot.start"),flush=True)
   probe.close()
"""
q=q.replace(anchor,probe+anchor)
qa.write_text(q,encoding='utf-8')


# R30: the real desktop screenshot revealed a 44px shopping button extending
# outside the original short header. Keep the existing single shared cart,
# but make the full navigation one coherent, unclipped editorial toolbar.
assert m['multipanel_revision']=='281-r29-integrated-candidate' and m['global_shopping_revision']=='281-r25-integrated-candidate' and sha(p)==m['index_sha256']
header_polish=r"""<style id="r30-header-composition">
body.delivery-v77.web-first:not(.vdeck-on)>header{box-sizing:border-box!important;height:auto!important;min-height:60px!important;max-height:none!important;padding:8px clamp(12px,3vw,42px)!important;gap:4px 16px!important;align-items:center!important;background:#292b20!important;border-bottom:1px solid #aa987355!important;isolation:isolate}
body.delivery-v77.web-first:not(.vdeck-on)>header>nav{min-width:0}
body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{align-self:center!important}
.r22-global-tools .r22-control{border-color:transparent;background:transparent;letter-spacing:.06em}
.r22-global-tools .r22-control:hover{border-color:#cdbb8d55;background:#515a3d}
.r22-global-tools .r22-bag{border-color:#cdbb8d55}
.r22-global-tools .r22-control:focus-visible{outline-offset:-2px}
@media(min-width:1050px){body.delivery-v77.web-first:not(.vdeck-on)>header>nav{flex:0 1 auto!important;justify-content:center!important;gap:clamp(8px,1vw,16px)!important}body.delivery-v77.web-first:not(.vdeck-on)>header>nav>a{min-height:44px;display:inline-flex;align-items:center}}
@media(min-width:600px) and (max-width:1049px){body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{order:1}body.delivery-v77.web-first:not(.vdeck-on)>header>nav{order:2;flex:1 1 100%!important;max-width:100%!important;justify-content:center!important;overflow:visible!important}body.delivery-v77.web-first:not(.vdeck-on)>header>nav>a{min-height:44px;display:inline-flex;align-items:center}}
@media(max-width:599px){body.delivery-v77.web-first:not(.vdeck-on)>header{padding:6px 12px!important;gap:2px!important;min-height:0!important}}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',header_polish+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),header_composition_revision='281-r30-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   header=page.locator('body > header')
   hero.scroll_into_view_if_needed()
   layout=header.evaluate('''(e)=>{const h=e.getBoundingClientRect();return {header:{top:h.top,bottom:h.bottom,height:h.height},items:[...e.querySelectorAll('nav>a,.r22-control')].map(n=>{const r=n.getBoundingClientRect();return {text:n.textContent.trim(),left:r.left,right:r.right,top:r.top,bottom:r.bottom,h:r.height}})}}''')
   assert len(layout['items'])==10,layout
   for item in layout['items']:
    assert item['top']>=layout['header']['top']-1 and item['bottom']<=layout['header']['bottom']+1,layout
    assert item['left']>=-1 and item['right']<=w+1,layout
    assert item['h']>=43,layout
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   print('R30 real header containment:',w,layout,flush=True)
   page.screenshot(path=f'qa-r6-{w}-r30-header.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R33: desktop window art direction for MacBook-sized browser viewports.
# Responsive geometry rather than browser sniffing; preserve the full source
# photograph, reading/book area, product label, captions and shared cart.
assert sha(p)==m['index_sha256']
mac_layout=r"""<style id="r33-desktop-window">
@media(min-width:1050px) and (max-height:820px){
#web-story #art-catalogue .ac-hero .ac-copy{padding-top:clamp(32px,6vh,60px)!important;padding-bottom:76px!important;width:min(34%,520px)!important}
#web-story #art-catalogue .ac-hero .ac-copy h1{font-size:clamp(39px,4.05vw,65px)!important;line-height:1.06!important}
#web-story #art-catalogue .ac-hero .ac-deck{font-size:clamp(16px,1.35vw,22px)!important;margin-bottom:15px!important}
#web-story #art-catalogue .ac-hero .r8-actions{gap:6px!important}
#web-story #art-catalogue #ac-library{padding-block:clamp(36px,6vh,58px)!important;row-gap:18px!important}
#web-story #art-catalogue #ac-library .ac-bandcopy h2{font-size:clamp(36px,3.7vw,60px)!important}
}
@media(min-width:1050px) and (min-resolution:2dppx){
#web-story #art-catalogue .r7-frame .ac-concept-scene{image-rendering:auto}
#web-story #art-catalogue .r20-reading-study svg{shape-rendering:geometricPrecision}
}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',mac_layout+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),desktop_window_revision='281-r33-macos-retina-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')


# Extend the R30 verified photographic detail to the original introduction.
# Its separately generated ritual-craft grid still referenced legacy low-res
# crops. Leave original archived templates and existing concept evidence intact.
assert sha(p)==m['index_sha256']
for name in ['native-label-detail.webp','native-pump-detail.webp']:
 assert (site/'media'/name).is_file()
s=p.read_text(encoding='utf-8')
pairs=[
 ("['v140-label.jpg','Close crop of the original concept bottle label','The label']","['native-label-detail.webp','Photographic detail of the Aesoap concept bottle label','The label']"),
 ("['v140-pump.jpg','Close crop of the original concept bottle pump','The pump']","['native-pump-detail.webp','Photographic detail of the Aesoap concept bottle pump','The pump']")
]
for old,new in pairs:
 assert s.count(old)==1,old
 s=s.replace(old,new)
continuity="""<style id="reference-intro-native-continuity">
#web-story #intro .ritual-craft-grid img[src*="native-"]{object-fit:contain!important;object-position:center!important;filter:none!important;transform:none!important;background:#302a20}
#web-story #intro .ritual-craft-grid figure{min-width:0;border-radius:0!important;box-shadow:none!important}
#web-story #art-catalogue #ac-craft .ac-gallery img[src*="native-"]{background:#302a20}
</style>"""
assert s.count('</body>')==1
p.write_text(s.replace('</body>',continuity+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),intro_native_material_revision='r31-native-intro-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   intro=page.locator('#intro .ritual-craft-grid')
   assert intro.count()==1
   for name,size in [('native-label-detail.webp',[360,310]),('native-pump-detail.webp',[400,280])]:
    image=intro.locator('img[src$='+json.dumps(name)+']')
    assert image.count()==1,name
    image.evaluate("(i)=>{i.loading='eager';return i.decode()}")
    assert image.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]")==size
    assert image.evaluate("(i)=>getComputedStyle(i).objectFit")=='contain'
   assert intro.locator('img[src$="v140-label.jpg"],img[src$="v140-pump.jpg"]').count()==0
   if intro.is_visible():
    intro.scroll_into_view_if_needed()
    intro.screenshot(path=f'qa-r6-{w}-native-intro-grid.png')
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R39: animated flame silhouette, anchored wick, independently phased
# reflected light. Do not move the candle vessel or the photographic plate.
assert sha(p)==m['index_sha256']
# R47: use the existing photographed flames and translucent candle-glass
# texture, not a second vector flame painted over the original. Small
# source-registered lossless crops with soft masks modulate exposure.
candle_patches={}
for wick,rect in enumerate([(230,255,100,110),(410,675,128,144),(1438,565,192,190)]):
 x,y,w,h=rect
 name=f'r47-candle-source-{wick}.webp'
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(asset),'-vf',f'crop={w}:{h}:{x}:{y}:exact=1','-frames:v','1','-c:v','libwebp','-lossless','1',str(site/'media'/name)],check=True)
 candle_patches[name]=sha(site/'media'/name)
living=r"""<style id="r39-living-candle">
#web-story .r39-light-receiver{mix-blend-mode:normal;pointer-events:none;animation:r39-receiver 2.73s ease-in-out infinite;animation-play-state:paused;opacity:.30}
#web-story .r39-flame{transform:none!important;animation:r39-flame-flicker 1.37s ease-in-out infinite;animation-play-state:paused;pointer-events:none}
#web-story #art-catalogue .ac-hero[data-r7-active=true]:not([data-r8-paused=true]) :is(.r39-flame,.r39-light-receiver),#web-story .r20-reading-study.r20-reading-active :is(.r39-flame,.r39-light-receiver){animation-play-state:running}
@keyframes r39-flame-flicker{0%,100%{filter:brightness(1.03);opacity:.83}9%{filter:brightness(1.14);opacity:1}21%{filter:brightness(.92);opacity:.70}33%{filter:brightness(1.10);opacity:.95}39%{filter:brightness(1.13);opacity:.98}46%{filter:brightness(.98);opacity:.77}57%{filter:brightness(1.16);opacity:1}73%{filter:brightness(.94);opacity:.75}87%{filter:brightness(1.07);opacity:.93}}
#web-story #art-catalogue .r8-scene .local-candle>ellipse:last-child{visibility:hidden}
@keyframes r39-receiver{0%,100%{filter:brightness(1.02);opacity:.21}9%{filter:brightness(1.12);opacity:.69}21%{filter:brightness(.94);opacity:.19}33%{filter:brightness(1.09);opacity:.64}39%{filter:brightness(1.14);opacity:.75}46%{filter:brightness(.98);opacity:.30}57%{filter:brightness(1.13);opacity:.73}73%{filter:brightness(.95);opacity:.23}87%{filter:brightness(1.08);opacity:.58}}
@media(prefers-reduced-motion:reduce){#web-story .r39-flame,#web-story .r39-light-receiver{animation:none!important;filter:none!important;opacity:0!important}}
</style><script id="r39-living-candle-js">
(()=>{'use strict';const NS='http://www.w3.org/2000/svg';const el=(tag,a)=>{const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(a))n.setAttribute(k,v);return n};
function init(){const home=document.querySelector('#art-catalogue .r8-scene'),library=document.querySelector('.r20-reading-study svg');if(!home||!library)return;
const specs=[[0,280,305,12,22,31,40,1.37,230,255,100,110],[1,474,747,16,26,58,48,1.69,410,675,128,144],[2,1534,659,18,44,88,74,1.13,1438,565,192,190]];
for(const [svg,name,points] of [[home,'home',specs],[library,'study',[specs[1]]]]){if(svg.querySelector('.r39-flame'))continue;
const defs=el('defs',{}),gradient=el('radialGradient',{id:'r47-feather-'+name});for(const [o,a] of [['0%','1'],['44%','1'],['75%','.36'],['100%','0']])gradient.append(el('stop',{offset:o,'stop-color':'white','stop-opacity':a}));defs.append(gradient);svg.prepend(defs);
const layer=el('g',{'aria-hidden':'true',class:'r39-light-layer','data-r47-source':'photographic'});
points.forEach(([source,x,y,rx,ry,gx,gy,duration,px,py,pw,ph],i)=>{
function patch(kind,cx,cy,mx,my){const id='r47-'+name+'-'+i+'-'+kind,mask=el('mask',{id,maskUnits:'userSpaceOnUse',x:px,y:py,width:pw,height:ph,'mask-type':'alpha'});mask.append(el('ellipse',{cx,cy,rx:mx,ry:my,fill:'url(#r47-feather-'+name+')'}));defs.append(mask);const image=el('image',{class:kind,href:'media/r47-candle-source-'+source+'.webp',x:px,y:py,width:pw,height:ph,mask:'url(#'+id+')','data-wick-x':x,'data-wick-y':y});image.style.animationDuration=duration+'s';image.style.animationDelay=(-i*.37)+'s';image.dataset.r42Wick=String(i);layer.append(image);}
patch('r39-light-receiver',x,y+12,gx,gy);patch('r39-flame',x,y-9,rx,ry);
});svg.append(layer);
}}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',living+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),candle_motion_revision='r47-native-candle-optics',candle_source_patches=candle_patches)
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   # The flame shape and localized reflected light must visibly change,
   # without moving the photographed candle jar or the entire scene.
   for area,label in [(hero,'home'),(page.locator('.r20-reading-study'),'library')]:
    area.scroll_into_view_if_needed()
    flame=area.locator('.r39-flame').last
    receiver=area.locator('.r39-light-receiver').last
    assert area.locator('.r39-flame').count()==(3 if label=='home' else 1)
    page.wait_for_function("(sel)=>getComputedStyle(document.querySelector(sel+' .r39-flame')).animationPlayState==='running'",arg='#art-catalogue .ac-hero' if label=='home' else '.r20-reading-study')
    coupling=area.evaluate('''root=>[...root.querySelectorAll('.r39-flame')].map(f=>{const g=root.querySelector('.r39-light-receiver[data-r42-wick="'+f.dataset.r42Wick+'"]'),a=f.getAnimations()[0],b=g.getAnimations()[0],ta=a.effect.getTiming(),tb=b.effect.getTiming(),old=[a.currentTime,b.currentTime],states=[a.playState,b.playState],samples=[];a.pause();b.pause();for(const t of [.09,.21,.39,.57]){a.currentTime=Number(ta.delay)+Number(ta.duration)*(1+t);b.currentTime=Number(tb.delay)+Number(tb.duration)*(1+t);samples.push([Number(getComputedStyle(f).opacity),Number(getComputedStyle(g).opacity)])}a.currentTime=old[0];b.currentTime=old[1];if(states[0]==='running')a.play();if(states[1]==='running')b.play();return {sameClock:ta.duration===tb.duration&&ta.delay===tb.delay,samples}})''')
    assert all(x['sameClock'] and all(x['samples'][i][0]>x['samples'][1][0] and x['samples'][i][1]>x['samples'][1][1] for i in [0,2,3]) for x in coupling),coupling
    print('R42 synchronized flame and local receiver:',w,label,coupling,flush=True)
    sample=flame.evaluate('''e=>{const a=e.getAnimations()[0];a.pause();const duration=Number(a.effect.getTiming().duration),delay=Number(a.effect.getTiming().delay);a.currentTime=duration+delay;const x=[getComputedStyle(e).filter,Number(getComputedStyle(e).opacity)];a.currentTime=duration+delay+duration*.21;const y=[getComputedStyle(e).filter,Number(getComputedStyle(e).opacity)];a.play();return [x,y]}''')
    assert sample[0][0]!=sample[1][0] and abs(sample[0][1]-sample[1][1])>.10,sample
    for patch in area.locator('.r39-light-layer image').all():
     assert patch.evaluate('''async e=>{const i=new Image();i.src=e.getAttribute("href");await i.decode();return i.naturalWidth===Number(e.getAttribute("width"))&&i.naturalHeight===Number(e.getAttribute("height"))&&e.hasAttribute("mask")}''')
    assert area.locator('.r39-light-layer path').count()==0

    # Freeze unrelated motion and measure actual pixels in the receiver ROI.
    area.evaluate("e=>{e.__r39Frozen=e.getAnimations({subtree:true}).map(a=>[a,a.playState]);for(const [a] of e.__r39Frozen)a.pause()}")
    rect=receiver.bounding_box();vp=page.viewport_size
    assert rect
    x=max(0,rect['x']);y=max(0,rect['y'])
    clip={'x':x,'y':y,'width':min(vp['width'],rect['x']+rect['width'])-x,'height':min(vp['height'],rect['y']+rect['height'])-y}
    assert clip['width']>8 and clip['height']>8,clip
    import subprocess
    frames=[]
    for phase in [0,.39]:
     receiver.evaluate("(e,p)=>{const a=e.getAnimations()[0],t=a.effect.getTiming();a.currentTime=Number(t.delay)+Number(t.duration)*(1+p)}",phase)
     fn=f'qa-r6-{w}-r39-{label}-{phase}.png'
     page.screenshot(path=fn,clip=clip)
     frames.append(subprocess.check_output(['ffmpeg','-v','error','-i',fn,'-f','rawvideo','-pix_fmt','rgb24','-']))
    assert len(frames[0])==len(frames[1]) and len(frames[0])>0
    delta=sum(abs(a-b) for a,b in zip(*frames))/len(frames[0])
    assert delta>=.8,(label,w,delta)
    area.evaluate("e=>{for(const [a,s] of e.__r39Frozen)if(s==='running')a.play();delete e.__r39Frozen}")
    print('R39 actual candle receiver RGB change:',w,label,delta,sample,flush=True)
   page.locator('#wl-11').scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero').dataset.r7Active==='false'")
   assert hero.locator('.r39-flame').first.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')


# R38: actual reference-GIF hand and paper poses, registered to the approved
# still photograph. This is a local image composite, not live-action footage.
# Source: user-provided Aesoap Library: Golden Reading Ritual.gif, frames
# 0/2/3/4/5, crop (103,270)-(257,374); no face, text, bottle or butterfly.
# Affine registration from 30 matching source features; ~2.21x native scale.
assert sha(p)==m['index_sha256']
import math, struct, zlib, base64
atlas=base64.b64decode(Path('assets/reference-reading-poses.webp.b64').read_text().strip(),validate=True)
assert hashlib.sha256(atlas).hexdigest()=='79adb5827210f642705301841a8ad84d3ac91cb2f11ee5a024cb71c50a131d08', 'Reference pose atlas integrity'
source=site/'media/r38-reference-reading-poses.webp';source.write_bytes(atlas)
aw,ah,fw=770,104,154
rgb=subprocess.check_output(['ffmpeg','-v','error','-i',str(source),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
assert len(rgb)==aw*ah*3
def clamp01(v):return min(1,max(0,v))
def pixel(frame,x,y):
    k=(y*aw+frame*fw+x)*3
    return rgb[k:k+3]
# Feather only the registered sleeve, hand, book and moving page, keeping the
# face and surrounding room pixel-identical. Motion mask rejects static pixels.
polygon=[(108,310),(132,298),(167,292),(191,278),(235,278),(252,295),(254,334),(240,358),(206,368),(117,370),(108,348)]
def feather(x,y):
    x+=103;y+=270
    inside=False;dist=1000
    for i,(ax,ay) in enumerate(polygon):
        bx,by=polygon[(i+1)%len(polygon)]
        if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax:inside=not inside
        dx,dy=bx-ax,by-ay
        t=clamp01(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy))
        dist=min(dist,math.hypot(x-ax-t*dx,y-ay-t*dy))
    return clamp01((dist if inside else -dist)/6+.5)*clamp01(min(x-103,257-x,y-270,374-y)/5)
def png_chunk(kind,data):
    return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
pose_files={}
for frame in range(1,5):
    delta=[[max(abs(a-b) for a,b in zip(pixel(frame,x,y),pixel(0,x,y))) for x in range(fw)] for y in range(ah)]
    spread=[[clamp01((max(delta[yy][xx] for yy in range(max(0,y-2),min(ah,y+3)) for xx in range(max(0,x-2),min(fw,x+3)))-9)/20) for x in range(fw)] for y in range(ah)]
    rows=[];alpha_count=0
    for y in range(ah):
        row=bytearray([0])
        for x in range(fw):
            local=[spread[yy][xx] for yy in range(max(0,y-2),min(ah,y+3)) for xx in range(max(0,x-2),min(fw,x+3))]
            a=round(255*feather(x,y)*sum(local)/len(local))
            alpha_count+=a>80
            color=[min(255,v+c) for v,c in zip(pixel(frame,x,y),(6,7,10))]
            row.extend(color+[a])
        rows.append(bytes(row))
    assert alpha_count>250,(frame,alpha_count)
    blob=b'\x89PNG\r\n\x1a\n'+png_chunk(b'IHDR',struct.pack('>IIBBBBB',fw,ah,8,6,0,0,0))+png_chunk(b'IDAT',zlib.compress(b''.join(rows),9))+png_chunk(b'IEND',b'')
    name=f'r38-reference-hand-{frame}.png';(site/'media'/name).write_bytes(blob)
    pose_files[name]=sha(site/'media'/name)
assert len(set(pose_files.values()))==4
reference_motion=r"""<style id="r38-reference-hand-motion">
#web-story .r22-page[data-r38-source=reference]{animation-name:r38-reference-cycle!important;animation-duration:6s!important;animation-timing-function:step-end!important;transform:none!important;transform-origin:0 0!important}
@keyframes r38-reference-cycle{0%,26.666667%,100%{opacity:0}12%{opacity:1}}
#web-story .r22-page[data-r38-source=reference]>g{animation-play-state:inherit}
#web-story .r22-page[data-r38-source=reference]:not([data-r38-ready=true]){opacity:0!important;animation-play-state:paused!important}
#web-story #art-catalogue .ac-hero .r22-page[data-r38-source=reference][data-r38-playing=false],#web-story .r20-reading-study .r22-page[data-r38-source=reference][data-r38-playing=false]{animation-play-state:paused!important}
#web-story .r22-page .r38-pose{opacity:0;animation-duration:6s;animation-iteration-count:infinite;animation-timing-function:step-end;animation-play-state:inherit;pointer-events:none}
#web-story .r38-pose[data-pose="1"]{animation-name:r38-pose1}
#web-story .r38-pose[data-pose="2"]{animation-name:r38-pose2}
#web-story .r38-pose[data-pose="3"]{animation-name:r38-pose3}
#web-story .r38-pose[data-pose="4"]{animation-name:r38-pose4}
@keyframes r38-pose1{0%,15.666667%,100%{opacity:0}12%{opacity:1}}
@keyframes r38-pose2{0%,19.333333%,100%{opacity:0}15.666667%{opacity:1}}
@keyframes r38-pose3{0%,23%,100%{opacity:0}19.333333%{opacity:1}}
@keyframes r38-pose4{0%,26.666667%,100%{opacity:0}23%{opacity:1}}
@media(prefers-reduced-motion:reduce){#web-story .r22-page[data-r38-source=reference],#web-story .r38-pose{animation:none!important;opacity:0!important}}
</style><script id="r38-reference-hand-js">
(()=>{'use strict';const ns='http://www.w3.org/2000/svg',mq=matchMedia('(prefers-reduced-motion: reduce)'),groups=new Set();let raf=0,pageActive=true,poseLoad=null;
const phaseByGroup=new WeakMap();
function animations(g){if(typeof g.getAnimations!=='function')return [];return g.getAnimations({subtree:true}).filter(a=>/^r38-(reference-cycle|pose[1-4])$/.test(a.animationName||''))}
function readPhase(g,list){const master=list.find(a=>a.animationName==='r38-reference-cycle');const n=Number(master?.currentTime);return master&&master.currentTime!==null&&Number.isFinite(n)?Math.max(0,n):(phaseByGroup.get(g)||0)}
function setPlaying(g,active){const list=animations(g);const phase=readPhase(g,list);phaseByGroup.set(g,phase);g.dataset.r38Playing=String(active);for(const a of list){if(a.playState!=='paused')a.pause();a.currentTime=phase;if(active)a.play()}}
function pauseAll(){if(raf)cancelAnimationFrame(raf);raf=0;for(const g of groups)setPlaying(g,false)}
function loadPoses(){if(!poseLoad)poseLoad=Promise.all(Array.from({length:4},(_,i)=>new Promise((resolve,reject)=>{const img=new Image();img.onload=()=>{if(img.decode)img.decode().then(()=>resolve(img),reject);else resolve(img)};img.onerror=reject;img.src='media/r38-reference-hand-'+(i+1)+'.png'})));return poseLoad}
function sync(){raf=0;for(const g of groups){const host=g.closest('.ac-hero,.r20-reading-study');if(!host)continue;const r=host.getBoundingClientRect(),onscreen=r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight&&r.left<innerWidth&&r.right>0;const active=g.dataset.r38Ready==='true'&&pageActive&&onscreen&&!document.hidden&&!mq.matches&&document.documentElement.dataset.aesoapPageActive!=='false'&&document.documentElement.dataset.aesoapScrolling!=='true'&&(host.classList.contains('ac-hero')?host.dataset.r7Active==='true'&&host.dataset.r8Paused!=='true'&&document.documentElement.dataset.aesoapOpening==='complete':host.classList.contains('r20-reading-active'));const previous=g.dataset.r38Playing;if(previous===String(active))continue;setPlaying(g,active)}}
function wake(){if(!raf)raf=requestAnimationFrame(sync)}
function init(){for(const group of document.querySelectorAll('.r22-page')){if(group.dataset.r38Source==='reference')continue;const layer=document.createElementNS(ns,'g');layer.setAttribute('transform','matrix(2.20935226 -0.00479371 0.00479371 2.20935226 613.45 554.35)');for(let i=1;i<=4;i++){const pose=document.createElementNS(ns,'image');pose.setAttribute('href','media/r38-reference-hand-'+i+'.png');pose.setAttribute('x','0');pose.setAttribute('y','0');pose.setAttribute('width','154');pose.setAttribute('height','104');pose.setAttribute('class','r38-pose');pose.setAttribute('data-pose',String(i));pose.setAttribute('aria-hidden','true');layer.append(pose)}group.replaceChildren(layer);group.dataset.r38Source='reference';groups.add(group);group.dataset.r38Ready='false';group.dataset.r38Playing='false';loadPoses().then(()=>{group.dataset.r38Ready='true';wake()},()=>{group.dataset.r38Ready='failed';wake()});const host=group.closest('.ac-hero,.r20-reading-study');if(host){new MutationObserver(wake).observe(host,{attributes:true,attributeFilter:['class','data-r7-active','data-r8-paused']});if('IntersectionObserver'in window)new IntersectionObserver(wake,{threshold:[0,.02]}).observe(host)}}wake()}
new MutationObserver(wake).observe(document.documentElement,{attributes:true,attributeFilter:['data-aesoap-page-active','data-aesoap-scrolling','data-aesoap-opening']});window.addEventListener('scroll',wake,{passive:true});window.addEventListener('aesoap-scroll-settled',wake);window.addEventListener('resize',wake,{passive:true});document.addEventListener('visibilitychange',()=>{if(document.hidden)pauseAll();else wake()});const preference=()=>{if(mq.matches)pauseAll();else wake()};if(mq.addEventListener)mq.addEventListener('change',preference);else mq.addListener(preference);window.addEventListener('pagehide',()=>{pageActive=false;pauseAll()});window.addEventListener('pageshow',()=>{pageActive=true;wake()});if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();window.addEventListener('load',init,{once:true});})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',reference_motion+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),reading_reference_revision='r58-native-220ms-poses-r57-integration-candidate',reading_hand_motion_status='reference GIF hand/book frames composited locally; limited native source resolution, not live-action footage',reading_reference_source_sha256=sha(source),reading_reference_pose_files=pose_files)
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
checks="""   for sel,label in [('#art-catalogue .ac-hero','home'),('.r20-reading-study','library')]:
    area=page.locator(sel)
    area.scroll_into_view_if_needed()
    group=area.locator('.r22-page[data-r38-source=reference]')
    assert group.count()==1 and group.locator('.r38-pose').count()==4
    assert group.locator('path').count()==0,'Synthetic paper shape must be replaced'
    for pose in group.locator('.r38-pose').all():
     assert pose.evaluate('''async e=>{const i=new Image();i.src=e.getAttribute('href');await i.decode();return i.naturalWidth===154&&i.naturalHeight===104}''')
    page.wait_for_function("(sel)=>getComputedStyle(document.querySelector(sel+' .r22-page')).animationPlayState==='running'",arg=sel)
    area.evaluate("e=>{e.__r38Frozen=e.getAnimations({subtree:true}).map(a=>[a,a.playState]);for(const [a] of e.__r38Frozen)a.pause()}")
    def reference_phase(ms):
     group.evaluate("(g,t)=>{for(const a of g.getAnimations({subtree:true})){a.pause();a.currentTime=t}}",ms)
    reference_phase(0)
    assert group.evaluate("e=>Number(getComputedStyle(e).opacity)")==0
    box=group.locator('.r38-pose').first.bounding_box()
    vp=page.viewport_size
    crop=None
    if box:
     x=max(0,box['x']);y=max(0,box['y']);cw=min(vp['width'],box['x']+box['width'])-x;ch=min(vp['height'],box['y']+box['height'])-y
     if cw>30 and ch>30:crop={'x':x,'y':y,'width':cw,'height':ch}
    if crop:page.screenshot(path=f'qa-r6-{w}-r38-{label}-rest.png',clip=crop)
    for phase,active_pose in [(830,'1'),(1050,'2'),(1270,'3'),(1490,'4')]:
     reference_phase(phase)
     active=group.locator('.r38-pose').evaluate_all("(nodes)=>nodes.filter(n=>Number(getComputedStyle(n).opacity)>.8).map(n=>n.dataset.pose)")
     assert active==[active_pose],(w,label,phase,active)
     if crop:page.screenshot(path=f'qa-r6-{w}-r38-{label}-pose{active_pose}.png',clip=crop)
    # Reject every frame overlap, including the boundary between original poses.
    sample=group.evaluate('''g=>{const a=g.getAnimations({subtree:true}),n=[...g.querySelectorAll('.r38-pose')],out=[];for(let t=700;t<=1620;t+=5){for(const x of a){x.pause();x.currentTime=t}const v=n.map(e=>Number(getComputedStyle(e).opacity)),parent=Number(getComputedStyle(g).opacity);out.push({t,visible:v.filter(x=>x>.01).length,partial:v.some(x=>x>.01&&x<.99),parent})}return out}''')
    assert all(x['visible']<=1 and not x['partial'] and (x['parent']<.01 or x['visible']==1) for x in sample),(w,label,sample)
    for phase in [930,950,1150,1170,1370,1390]:
     reference_phase(phase)
     if crop:page.screenshot(path=f'qa-r6-{w}-r50-{label}-boundary{phase}.png',clip=crop)
    print('R50 original 220ms frame cadence, zero simultaneous poses:',w,label,len(sample),flush=True)
    if crop:
     pa=f'qa-r6-{w}-r38-{label}-rest.png';pb=f'qa-r6-{w}-r38-{label}-pose3.png'
     values=[subprocess.check_output(['ffmpeg','-v','error','-i',name,'-f','rawvideo','-pix_fmt','rgb24','-']) for name in (pa,pb)]
     assert len(values[0])==len(values[1])
     diff=sum(abs(a-b) for a,b in zip(*values))/len(values[0])
     assert diff>1.0,(w,label,diff)
     print('R38 actual rendered hand and page region:',w,label,diff,flush=True)
    reference_phase(0)
    area.evaluate("e=>{for(const [a,state] of e.__r38Frozen)if(state==='running')a.play();delete e.__r38Frozen}")
    group.evaluate("g=>{for(const a of g.getAnimations({subtree:true})){a.currentTime=0;a.play()}}")
    page.wait_for_function("(sel)=>{const g=document.querySelector(sel+' .r22-page');return Number(getComputedStyle(g).opacity)>.9&&Array.from(g.querySelectorAll('.r38-pose')).some(n=>Number(getComputedStyle(n).opacity)>.9)}",arg=sel,timeout=2400)
    page.screenshot(path=f'qa-r6-{w}-r38-{label}-natural-playback.png')
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>!document.querySelector('.r20-reading-study').classList.contains('r20-reading-active')")
   assert page.locator('.r20-reading-study .r38-pose').first.evaluate("e=>getComputedStyle(e).animationPlayState")=='paused'
   assert page.locator('.r20-reading-study .r38-pose').evaluate_all("(nodes)=>nodes.every(e=>getComputedStyle(e).animationPlayState==='paused')")
   library_group=page.locator('.r20-reading-study .r22-page[data-r38-source=reference]')
   assert library_group.evaluate("e=>getComputedStyle(e.firstElementChild).animationPlayState==='paused'")
   page.wait_for_function("()=>{const e=document.querySelector('.r20-reading-study .r22-page');return e.dataset.r38Playing==='false'&&e.getAnimations({subtree:true}).every(a=>a.playState==='paused')}")
   frozen=library_group.evaluate("e=>e.getAnimations({subtree:true}).map(a=>Number(a.currentTime))")
   page.wait_for_timeout(350)
   assert library_group.evaluate("e=>e.getAnimations({subtree:true}).map(a=>Number(a.currentTime))")==frozen
   page.locator('.r20-reading-study').scroll_into_view_if_needed()
   page.wait_for_function("()=>{const e=document.querySelector('.r20-reading-study .r22-page');return e.dataset.r38Playing==='true'&&e.getAnimations({subtree:true}).every(a=>a.playState==='running')}")
   hero.scroll_into_view_if_needed()
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Cold-entry acceptance: observe genuinely autonomous animation without
# changing the timeline, manually seeking, or forcing animation play.
q=qa.read_text(encoding='utf-8')
anchor="  browser.close()"
assert q.count(anchor)==1
cold_checks="""  for w,h in [(1440,900),(390,844)]:
   fresh=browser.new_page(viewport={'width':w,'height':h},reduced_motion='no-preference')
   fresh.goto(base+'?reading-cold=1#ac-home',wait_until='load')
   fresh.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'")
   for sel,label in [('#art-catalogue .ac-hero','home'),('.r20-reading-study','library')]:
    if label=='library':fresh.locator(sel).scroll_into_view_if_needed()
    result=fresh.evaluate('''async sel=>{const g=document.querySelector(sel+' .r22-page[data-r38-source=reference]');if(!g)throw Error('missing reference hand');const start=performance.now(),seen=new Set();let first=null,frames=0;while(performance.now()-start<6700){await new Promise(r=>requestAnimationFrame(r));const visible=Number(getComputedStyle(g).opacity)>.85;if(visible){for(const n of g.querySelectorAll('.r38-pose'))if(Number(getComputedStyle(n).opacity)>.85){seen.add(n.dataset.pose);frames++;if(first===null)first=performance.now()-start}}if(seen.size===4)break}return {seen:[...seen],first,frames,active:g.dataset.r38Playing}}''',sel)
    assert set(result['seen'])=={'1','2','3','4'} and result['first'] is not None and result['first']<4600 and result['frames']>=4 and result['active']=='true',(w,label,result)
    print('R39 unforced cold-entry four-pose playback:',w,label,result,flush=True)
    fresh.screenshot(path=f'qa-r6-{w}-r39-{label}-cold-entry.png')
   fresh.close()
"""
q=q.replace(anchor,cold_checks+anchor)
qa.write_text(q,encoding='utf-8')


# R38 user-requested single-row persistent brand header.
# Move (not clone or delete) the seven original chapter links into the
# normal document flow below the hero. Only the original wordmark and
# shared Shop / Account / Bag stay pinned at every scroll position.
assert sha(p)==m['index_sha256']
single_header=r"""<style id="r38-single-row-header">
body.delivery-v77.web-first:not(.vdeck-on)>header{position:sticky!important;top:0!important;box-sizing:border-box!important;display:flex!important;flex-wrap:nowrap!important;justify-content:space-between!important;align-items:center!important;height:auto!important;min-height:58px!important;max-height:76px!important;padding:6px clamp(12px,2.7vw,42px)!important;gap:8px!important;z-index:1000!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>nav{display:none!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{order:0!important;flex:0 0 auto!important;min-width:0!important;max-width:none!important;margin:0 0 0 auto!important;gap:clamp(2px,.7vw,10px)!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools>.r22-control{min-width:44px!important;min-height:44px!important;flex-shrink:0!important}
#web-story #art-catalogue .r38-chapter-nav{position:relative!important;inset:auto!important;z-index:auto!important;box-sizing:border-box;display:grid!important;grid-template-columns:repeat(7,minmax(0,1fr));width:100%!important;padding:12px clamp(12px,4vw,58px)!important;gap:4px 10px!important;background:#292b20;color:#f3e6cf;align-items:center}
#web-story #art-catalogue .r38-chapter-nav>a{display:flex!important;min-width:0;min-height:44px;align-items:center;justify-content:center;text-align:center;white-space:normal;color:#f3e6cf!important;text-decoration:none;font:500 12px/1.3 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase}
#web-story #art-catalogue .r38-chapter-nav>a:focus-visible{outline:2px solid #d4b36c;outline-offset:-3px}
html:has(body.delivery-v77.web-first:not(.vdeck-on)){scroll-padding-top:var(--r22-header-height,70px)!important}
@media(max-width:599px){
body.delivery-v77.web-first:not(.vdeck-on)>header{min-height:56px!important;max-height:68px!important;padding:6px 10px!important;gap:4px!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools>.r22-control{padding:4px 6px!important;letter-spacing:0!important}
body.delivery-v77.web-first:not(.vdeck-on)>header>.r22-global-tools{gap:2px!important}
#web-story #art-catalogue .r38-chapter-nav{grid-template-columns:repeat(4,minmax(0,1fr));padding:6px 10px!important;gap:0 4px!important}
#web-story #art-catalogue .r38-chapter-nav>a{font-size:10px;letter-spacing:.04em}
}
</style><script id="r38-single-row-header-js">
(()=>{'use strict';function init(){const header=document.querySelector('body > header'),hero=document.querySelector('#art-catalogue .ac-hero');if(!header||!hero)return;const nav=header.querySelector(':scope > nav')||document.querySelector('.r38-chapter-nav');if(!nav)return;nav.classList.add('r38-chapter-nav');nav.setAttribute('aria-label','Story chapters');if(nav.parentElement===header)hero.after(nav);for(const a of nav.querySelectorAll('a'))if(a.hash==='#wl-1')a.setAttribute('href','#wl-2');const size=()=>document.documentElement.style.setProperty('--r22-header-height',Math.ceil(header.getBoundingClientRect().height+12)+'px');size();header.dataset.r38SingleRow='true';}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();window.addEventListener('pageshow',init);})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
# Keep runtime navigation lookup available to existing original handlers.
s=s.replace("body > header nav a, #parody a","body > header nav a, .r38-chapter-nav a, #parody a")
s=s.replace('</body>',single_header+'</body>')
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),persistent_header_revision='281-r38-single-row-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
# The original tests assumed the seven story links lived within the sticky
# header. Preserve count, bounds, minimum touch target and content parity,
# but now assert those links are a normal-flow chapter strip.
q=q.replace("page.locator('body > header nav')","page.locator('.r38-chapter-nav')")
q=q.replace("document.querySelectorAll('body>header nav a')","document.querySelectorAll('.r38-chapter-nav a')")
assert q.count("assert len(layout['items'])==10,layout")==1
q=q.replace("assert len(layout['items'])==10,layout","assert len(layout['items'])==3,layout")
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   fixed_header=page.locator('body > header')
   chapter_nav=page.locator('.r38-chapter-nav')
   assert fixed_header.locator('nav').count()==0
   assert chapter_nav.locator('a').count()==7
   assert chapter_nav.evaluate("(e)=>getComputedStyle(e).position==='relative'&&!e.closest('header')")
   assert chapter_nav.locator('a').evaluate_all("(aa)=>aa.every(a=>a.getBoundingClientRect().height>=43)")
   for cid in ['ac-home','ac-craft','ac-compare','wl-2','wl-4','wl-11']:
    target=page.locator('#'+cid)
    assert target.count()==1,cid
    target.evaluate("(e)=>e.scrollIntoView({block:'start',behavior:'instant'})")
    page.wait_for_function("()=>document.querySelector('body > header').dataset.r38SingleRow==='true'")
    rect=fixed_header.evaluate('''(e)=>{const r=e.getBoundingClientRect(),a=[...e.querySelectorAll('.r22-global-tools .r22-control')].map(x=>{const b=x.getBoundingClientRect();return {top:b.top,bottom:b.bottom,left:b.left,right:b.right}});return {top:r.top,bottom:r.bottom,h:r.height,items:a,navCount:e.querySelectorAll('nav').length}}''')
    assert abs(rect['top'])<=2 and 44<=rect['h']<=77 and rect['navCount']==0, (cid,rect)
    assert len(rect['items'])==3 and all(x['top']>=rect['top']-1 and x['bottom']<=rect['bottom']+1 and x['left']>=-1 and x['right']<=w+1 for x in rect['items']),(cid,rect)
    assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
    if cid in ['ac-craft','wl-4']:
     page.screenshot(path=f'qa-r6-{w}-r38-{cid}-single-header.png')
   data['single_row_header']=True
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R41 Campaign book art direction: retain all three actions and original
# assets, but give the reading card a dedicated landscape exhibition row.
# Use the existing warm library panorama rather than stretching the
# 211x194 original campaign thumbnail. Original media stays in the release.
assert sha(p)==m['index_sha256']
book=site/'media/v200-library-panorama.webp'
original_book=site/'media/v24-read.jpg'
assert book.is_file() and original_book.is_file()
campaign_wide=r"""<style id="r41-campaign-book">
#web-story #wl-7 .atelier-tiles.r21-panel-gallery{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:clamp(12px,2vw,26px)!important}
#web-story #wl-7 .r21-panel-gallery .r41-book-panel{grid-column:1/-1!important;order:-1;align-items:stretch!important;padding:clamp(12px,2vw,24px)!important;background:#292e22!important}
#web-story #wl-7 .r41-book-panel .atelier-tile-image{display:flex!important;align-items:center!important;justify-content:center!important;width:100%!important;max-width:100%!important;min-width:0!important;height:auto!important;min-height:0!important;aspect-ratio:auto!important;overflow:hidden!important;background:#241e15!important;border:1px solid #82785e!important;padding:0!important;box-sizing:border-box!important}
#web-story #wl-7 .r41-book-panel .atelier-tile-image img{display:block!important;width:min(100%,682px)!important;max-width:100%!important;height:auto!important;max-height:none!important;aspect-ratio:682/147!important;object-fit:contain!important;object-position:center!important;filter:none!important;transform:none!important}
#web-story #wl-7 .r41-book-panel figcaption{font-size:clamp(15px,1.4vw,21px)!important;text-align:left!important}
#web-story #wl-7 .r41-book-panel .group-narrative{margin:0!important;max-width:66ch;text-align:left!important}
@media(max-width:599px){#web-story #wl-7 .atelier-tiles.r21-panel-gallery{grid-template-columns:minmax(0,1fr)!important}#web-story #wl-7 .r41-book-panel{padding:12px!important}}
</style><script id="r41-campaign-book-js">
(()=>{'use strict';function init(){const gallery=document.querySelector('#wl-7 .atelier-tiles');if(!gallery)return;const image=gallery.querySelector('img[src$="v24-read.jpg"]');if(!image)return;const card=image.closest('figure');if(!card)return;card.classList.add('r41-book-panel');gallery.prepend(card);image.dataset.originalSource=image.getAttribute('src');image.src='media/v200-library-panorama.webp';image.alt='Warm library concept with stacked books, a red flower and candlelight';image.width=682;image.height=147;image.style.setProperty('--r21-source-width','682px');}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();window.addEventListener('pageshow',init);})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',campaign_wide+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),campaign_book_revision='281-r41-wide-native-candidate',campaign_book_source_pixels=[682,147],campaign_original_book_sha256=sha(original_book))
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   campaign=page.locator('#wl-7')
   book=campaign.locator('.r41-book-panel')
   assert book.count()==1 and campaign.locator('.r21-panel-gallery .r21-panel').count()==3
   image=book.locator('img')
   image.evaluate("(i)=>{i.loading='eager';return i.decode()}")
   assert image.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]")==[682,147]
   assert image.get_attribute('data-original-source').endswith('v24-read.jpg')
   image.evaluate("(i)=>i.scrollIntoView({block:'center',behavior:'instant'})")
   geo=book.evaluate('''e=>{const i=e.querySelector('img'),a=i.parentElement,g=e.parentElement,r=i.getBoundingClientRect(),b=e.getBoundingClientRect(),c=g.getBoundingClientRect(),t=a.getBoundingClientRect();return {image:[r.width,r.height],card:b.width,gallery:c.width,frame:t.width,fit:getComputedStyle(i).objectFit,links:g.querySelectorAll('figure a').length}}''')
   assert geo['links']==3 and geo['card']>=geo['gallery']-2 and geo['image'][0]<=682.5 and geo['image'][0]>=min(geo['frame']-3,680),geo
   assert abs(geo['image'][0]/geo['image'][1]-682/147)<.06 and geo['fit']=='contain',geo
   assert book.locator('a').get_attribute('href')=='#wl-8'
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   page.screenshot(path=f'qa-r6-{w}-r41-wide-campaign-book.png')
   data['campaign_book_geometry']=geo
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R37: desktop editorial canvas and chapter-heading clearance.
# Retain all source images inside their editorial panels; retire only the
# repeated decorative photographic backgrounds on the three affected chapters.
assert sha(p)==m['index_sha256']
desktop_editorial=r"""<style id="r37-desktop-editorial-anchors">
@media(min-width:1050px){
#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel{background-image:none!important;background-color:#292f22!important;isolation:isolate}
#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel::before,#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel::after{background-image:none!important;animation:none!important}
#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel :is(.visual-scene,.atelier-campaign){background-image:none!important;background-color:transparent!important}
#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel :is(.visual-scene,.atelier-campaign)::before,#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel :is(.visual-scene,.atelier-campaign)::after{background-image:none!important;animation:none!important}
#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel .visual-heading{color:#f3e6cf!important}
}
html:has(body.delivery-v77.web-first:not(.vdeck-on)){scroll-padding-top:var(--r22-header-height,144px)!important}
#web-story :is(section[id^="wl-"],#ac-library){scroll-margin-top:8px!important}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',desktop_editorial+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),desktop_editorial_anchors_revision='281-r37-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   if w>=1050:
    for cid,count in [('wl-4',3),('wl-5',2),('wl-7',3)]:
     section=page.locator('#'+cid)
     section.evaluate("(e)=>e.scrollIntoView({block:'start',behavior:'instant'})")
     page.wait_for_function('''(id)=>{const e=document.getElementById(id),h=document.querySelector('body > header'),t=e.querySelector('.visual-heading,h2,h3');if(!t)return false;const r=t.getBoundingClientRect(),b=h.getBoundingClientRect().bottom;return r.top>=b-1&&r.top<innerHeight&&r.bottom<=innerHeight+1}''',arg=cid)
     assert section.locator('.r21-panel').count()==count
     assert section.evaluate("e=>getComputedStyle(e).backgroundImage==='none'&&getComputedStyle(e,'::before').backgroundImage==='none'&&getComputedStyle(e,'::after').backgroundImage==='none'")
     page.screenshot(path=f'qa-r6-{w}-r37-{cid}-heading.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# Desktop product introduction: re-use the actual approved photographic
# plate at its native resolution, rather than stretching v24's small crop.
# The historic source image and original classroom templates remain intact.
assert sha(p)==m['index_sha256']
product_plate=site/'media/native-product-ritual.webp'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(asset),'-vf','crop=530:690:1010:190','-frames:v','1','-c:v','libwebp','-quality','95',str(product_plate)],check=True)
assert product_plate.stat().st_size>2000
s=p.read_text(encoding='utf-8')
# The botanical opener now renders a separate art stage and intentionally
# hides its legacy base photograph. Put the native photograph in the actual
# product introduction, rather than asserting visibility of a hidden opener.
old="wide.addEventListener?wide.addEventListener('change',imageMode):wide.addListener(imageMode);imageMode();"
new=old+"const nativeIntro=product.querySelector('.atelier-visual>img');if(nativeIntro){nativeIntro.src='media/native-product-ritual.webp';nativeIntro.alt='Photographic Aesoap concept amber hand wash bottle in natural window light';}"
assert s.count(old)==1,'Expected original product introduction runtime'
s=s.replace(old,new)
product_style="""<style id="native-desktop-product-plate">
#web-story img[src$="native-product-ritual.webp"]{object-fit:contain!important;object-position:center!important;filter:none!important;transform:none!important;background:#302a20!important}
</style>"""
assert s.count('</body>')==1
p.write_text(s.replace('</body>',product_style+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),native_desktop_product_revision='native-photographic-530x690-all-viewports-candidate',native_desktop_product_sha256=sha(product_plate))
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   product=page.locator('#intro .atelier-product .atelier-visual>img[src$="native-product-ritual.webp"]')
   assert product.count()==1
   product.evaluate("(i)=>{i.loading='eager';return i.decode()}")
   assert product.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]")==[530,690]
   assert product.evaluate("(i)=>getComputedStyle(i).objectFit")=='contain'
   assert product.evaluate("(i)=>getComputedStyle(i).filter")=='none'
   product.evaluate("(i)=>i.scrollIntoView({block:'center',inline:'nearest',behavior:'instant'})")
   print('R40 native intro geometry:',w,product.evaluate("(i)=>{const r=i.getBoundingClientRect(),s=getComputedStyle(i);return {x:r.x,y:r.y,w:r.width,h:r.height,display:s.display,visibility:s.visibility,chapter:i.closest('section')?.id}}"),flush=True)
   page.wait_for_function("()=>{const i=Array.from(document.querySelectorAll('#intro .atelier-product img')).find(i=>i.getAttribute('src')?.endsWith('native-product-ritual.webp')),r=i?.getBoundingClientRect(),s=i&&getComputedStyle(i);return !!r&&s.visibility==='visible'&&s.display!=='none'&&r.width>80&&r.height>80&&r.top<innerHeight&&r.bottom>0&&r.left>=-2&&r.right<=innerWidth+2}")
   # Capture the actually painted viewport, avoiding the locator's endless
   # stability wait on the animated ancestor. Do not change site animation.
   page.screenshot(path=f'qa-r6-{w}-native-responsive-product.png')
   assert page.locator('template[id^=wl-original]').count()==11
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')




# Native archival texture plates: preserve the authentic small texture and
# decorative textile sources; do not stretch them across large display boxes.
assert sha(p)==m['index_sha256']
for name in ['v180-texture-concept.webp','v150-left-textile.webp','v150-right-textile.webp']:
 assert (site/'media'/name).is_file(),name
texture_plates="""<style id="native-texture-plates">
#web-story #art-catalogue #ac-craft .ac-gallery a:has(img[src$="v180-texture-concept.webp"]){background:#302a20!important;isolation:isolate}
#web-story #art-catalogue #ac-craft .ac-gallery img[src$="v180-texture-concept.webp"]{display:block!important;object-fit:contain!important;object-position:center!important;width:min(100%,231px)!important;max-width:231px!important;height:auto!important;max-height:100px!important;aspect-ratio:231/100;align-self:center!important;justify-self:center!important;margin:auto!important;transform:none!important;filter:none!important}
#web-story :is(#site-opening,#wl-11) img.v150-textile.left{object-fit:contain!important;object-position:center!important;max-width:108px!important;max-height:467px!important;transform:none!important;filter:none!important}
#web-story :is(#site-opening,#wl-11) img.v150-textile.right{object-fit:contain!important;object-position:center!important;max-width:114px!important;max-height:455px!important;transform:none!important;filter:none!important}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',texture_plates+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),native_texture_plates_revision='r35-native-textures-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   texture=page.locator('#ac-craft .ac-gallery img[src$="v180-texture-concept.webp"]')
   assert texture.count()==1
   texture.evaluate("(i)=>{i.loading='eager';return i.decode()}")
   assert texture.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]")==[231,100]
   def assert_native_image(im):
    measure=im.evaluate("""(i)=>{const r=i.getBoundingClientRect(),s=getComputedStyle(i);return {w:r.width,h:r.height,nw:i.naturalWidth,nh:i.naturalHeight,fit:s.objectFit,scale:Math.min(r.width/i.naturalWidth,r.height/i.naturalHeight)}}""")
    assert measure['w']>0 and measure['h']>0 and measure['fit']=='contain' and measure['scale']<=1.01,measure
    return measure
   records=[assert_native_image(texture)]
   for im in page.locator(':is(#site-opening,#wl-11) img.v150-textile:visible').all():
    im.evaluate("(i)=>{i.loading='eager';return i.decode()}")
    records.append(assert_native_image(im))
   data['native_texture_plates']=records
   gallery=page.locator('#ac-craft .ac-gallery')
   gallery.scroll_into_view_if_needed()
   gallery.screenshot(path=f'qa-r6-{w}-native-texture-plates.png')
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')



# Visual inspection of the passing native-texture screenshots exposed uneven
# photo baselines and overlaid captions. Give all three studies a deliberate
# shared mounting frame with a separate, aligned editorial caption.
assert sha(p)==m['index_sha256']
atelier_alignment="""<style id="r36-material-atelier-alignment">
#web-story #art-catalogue #ac-craft .ac-gallery{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:clamp(10px,1.2vw,20px)!important;align-items:stretch!important}
#web-story #art-catalogue #ac-craft .ac-gallery a{box-sizing:border-box;display:grid!important;grid-template-rows:clamp(110px,9.5vw,148px) 1fr!important;height:auto!important;min-height:0!important;gap:12px;padding:clamp(10px,1vw,16px)!important;background:#302a20!important;color:#f0e3cb!important;border:1px solid #a38e6e!important;box-shadow:none!important;align-items:center!important;justify-items:center!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>img{display:block!important;grid-row:1;width:100%!important;height:100%!important;max-height:148px!important;max-width:100%!important;object-fit:contain!important;object-position:center!important;aspect-ratio:auto!important;align-self:center!important;justify-self:center!important;filter:none!important;transform:none!important;margin:0!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>img[src$="v180-texture-concept.webp"]{width:min(100%,231px)!important;height:auto!important;max-height:100px!important;max-width:231px!important;aspect-ratio:231/100!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>span:not(.ac-cinema-light){box-sizing:border-box;position:static!important;inset:auto!important;grid-row:2;align-self:stretch!important;justify-self:stretch!important;display:block!important;min-height:62px;padding:12px 0 4px!important;border-top:1px solid #8c795b;background:transparent!important;color:#f0e3cb!important;font:400 clamp(13px,1.1vw,16px)/1.35 Georgia,serif!important;letter-spacing:.025em!important;text-transform:none!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>span:not(.ac-cinema-light) small{color:#cbbda1!important;font:400 12px/1.4 Georgia,serif!important;margin-top:4px}
#web-story #art-catalogue #ac-craft .ac-gallery .ac-cinema-light{display:none!important}
@media(max-width:599px){
#web-story #art-catalogue #ac-craft .ac-gallery{grid-template-columns:minmax(0,1fr)!important}
#web-story #art-catalogue #ac-craft .ac-gallery a{grid-template-columns:minmax(0,44%) minmax(0,1fr)!important;grid-template-rows:minmax(126px,auto)!important;min-height:148px!important;gap:12px;padding:10px!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>img{grid-column:1;grid-row:1;height:112px!important;max-height:112px!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>img[src$="v180-texture-concept.webp"]{height:auto!important;max-height:100px!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>span:not(.ac-cinema-light){grid-column:2;grid-row:1;align-self:center!important;min-height:0;border-top:0;border-left:1px solid #8c795b;padding:8px 0 8px 12px!important;font-size:16px!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',atelier_alignment+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),material_atelier_alignment_revision='r36-editorial-mount-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   gallery=page.locator('#ac-craft .ac-gallery')
   gallery.scroll_into_view_if_needed()
   mounts=gallery.locator('a').evaluate_all("""(cards)=>cards.map(c=>{const i=c.querySelector('img'),s=c.querySelector('span:not(.ac-cinema-light)'),r=i.getBoundingClientRect(),t=s.getBoundingClientRect(),b=c.getBoundingClientRect();return {image:[r.left,r.top,r.right,r.bottom],caption:[t.left,t.top,t.right,t.bottom],card:[b.left,b.top,b.right,b.bottom],text:s.textContent.trim(),position:getComputedStyle(s).position,scale:Math.min(r.width/i.naturalWidth,r.height/i.naturalHeight)}})""")
   assert len(mounts)==3 and all(x['position']=='static' and x['text'] for x in mounts),mounts
   assert all(x['card'][3]-x['card'][1]>=140 for x in mounts),mounts
   print('Material mounts actual dimensions:',w,[(round(x['card'][2]-x['card'][0]),round(x['card'][3]-x['card'][1])) for x in mounts],flush=True)
   for mount in mounts:
    i,t,b=mount['image'],mount['caption'],mount['card']
    assert i[0]>=b[0]-1 and i[2]<=b[2]+1 and t[0]>=b[0]-1 and t[2]<=b[2]+1 and t[3]<=b[3]+1,mount
    assert (i[2]<=t[0]+1 if w<600 else i[3]<=t[1]+1),mount
   assert mounts[2]['scale']<=1.01,mounts
   if w>=600: assert max(x['caption'][1] for x in mounts)-min(x['caption'][1] for x in mounts)<=2,mounts
   else: assert all(mounts[j]['card'][3]<=mounts[j+1]['card'][1]+1 for j in range(2)),mounts
   data['material_atelier_alignment']=mounts
   gallery.screenshot(path=f'qa-r6-{w}-editorial-material-alignment.png')
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# User-approved reference: the FIRST panel of r36-visual-audit.jpg shows
# the existing v150 botanical product stage, not the separate reading plate.
# Reuse precisely the same scene and bottle assets on desktop, tablet and phone.
# Keep the reading hero, classroom narrative, shopping and full media intact.
assert sha(p)==m['index_sha256']
for name in ['v150-botanical-set.webp','v150-hero-bottle.webp']:
 assert (site/'media'/name).is_file(),name
reference_parity="""<style id="r37-reference-botanical-parity">
#web-story #site-opening .atelier-hero .v150-stage-core .v150-set{image-rendering:auto}
#web-story #site-opening .atelier-hero .v150-stage-core .v150-bottle{image-rendering:auto}
@media(max-width:1049px){
#web-story #site-opening .atelier-hero{--reference-art-height:clamp(300px,49vw,420px);position:relative!important;display:flex!important;flex-direction:column!important;min-height:0!important;height:auto!important;overflow:hidden!important;isolation:isolate;background:#29291e!important;color:#f9edd7!important;gap:0!important}
#web-story #site-opening .atelier-hero::before,#web-story #site-opening .atelier-hero::after{display:none!important}
#web-story #site-opening .atelier-hero>.atelier-visual{order:0;position:relative!important;inset:auto!important;display:block!important;width:100%!important;max-width:none!important;height:var(--reference-art-height)!important;min-height:0!important;max-height:none!important;aspect-ratio:auto!important;flex:none!important;overflow:hidden!important;background:#362b20!important;z-index:0!important;transform:none!important;filter:none!important}
#web-story #site-opening .atelier-hero .atelier-visual>img,#web-story #site-opening .atelier-hero .atelier-visual::after,#web-story #site-opening .atelier-hero .atelier-visual>.ritual-embroidery,#web-story #site-opening .atelier-hero .atelier-visual>.thread-motion-layer{display:none!important}
#web-story #site-opening .atelier-hero .v150-stage{display:block!important;position:absolute!important;inset:0!important;overflow:hidden!important;isolation:isolate;pointer-events:none}
#web-story #site-opening .atelier-hero .v150-stage-core{position:absolute!important;left:50%!important;bottom:0!important;height:100%!important;width:calc(var(--reference-art-height)*2.4137931)!important;max-width:none!important;aspect-ratio:1260/522!important;transform:translateX(-50%)!important;scale:1!important;overflow:visible!important}
#web-story #site-opening .atelier-hero .v150-stage-core>.v150-set{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;object-fit:contain!important;object-position:center!important;transform:none!important;scale:none!important;visibility:visible!important;opacity:1!important;mask-image:none!important;-webkit-mask-image:none!important;filter:none!important}
#web-story #site-opening .atelier-hero .v150-stage-core>.v150-bottle{position:absolute!important;inset:auto!important;left:40.8%!important;bottom:9%!important;height:87%!important;width:auto!important;max-width:none!important;object-fit:contain!important;transform:translateX(-50%)!important;scale:none!important;visibility:visible!important;opacity:1!important;mask-image:none!important;-webkit-mask-image:none!important;filter:drop-shadow(5px 7px 6px #19180e35)!important;z-index:1}
#web-story #site-opening .atelier-hero>.atelier-copy{order:1;position:relative!important;inset:auto!important;width:100%!important;max-width:none!important;height:auto!important;min-height:0!important;display:flex!important;flex-direction:column!important;justify-content:flex-start!important;align-items:flex-start!important;text-align:left!important;padding:clamp(22px,4vw,44px) clamp(22px,6vw,60px)!important;background:#29291e!important;color:#f9edd7!important;z-index:3!important}
#web-story #site-opening .atelier-hero .atelier-title{max-width:16ch!important;font-size:clamp(35px,5.7vw,64px)!important;line-height:1.03!important;color:#f9edd7!important}
#web-story #site-opening .atelier-hero .atelier-words{max-width:36ch!important;font-style:italic;color:#e8d8b9!important;line-height:1.5!important}
#web-story #site-opening .atelier-hero .atelier-link{background:#963f2d!important;color:#fff0d4!important;border:1px solid #bc7859!important;min-height:44px!important;display:inline-flex!important;align-items:center!important;padding:12px 20px!important;text-decoration:none!important}
#web-story #site-opening .atelier-hero .v150-chapter-rail,#web-story #site-opening .atelier-hero>.v150-textile{display:none!important}
}
@media(max-width:599px){
#web-story #site-opening .atelier-hero{--reference-art-height:clamp(222px,73vw,300px)}
#web-story #site-opening .atelier-hero .v150-stage-core{transform:translateX(-54%)!important}
}
@media(prefers-reduced-motion:reduce){#web-story #site-opening .v150-stage-core{scale:1!important;animation:none!important;transition:none!important}}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',reference_parity+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),reference_botanical_parity_revision='r37-approved-first-panel-all-devices-candidate',reference_botanical_sources=['v150-botanical-set.webp','v150-hero-bottle.webp'])
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   approved=page.locator('#site-opening .atelier-hero')
   assert approved.count()==1
   approved.evaluate("(e)=>e.scrollIntoView({block:'start',behavior:'instant'})")
   for selector,source,size in [('.v150-set','v150-botanical-set.webp',[1260,522]),('.v150-bottle','v150-hero-bottle.webp',[173,366])]:
    im=approved.locator(selector)
    assert im.count()==1
    im.evaluate("(i)=>{i.loading='eager';return i.decode()}")
    assert im.is_visible() and im.get_attribute('src').endswith(source)
    assert im.evaluate("(i)=>[i.naturalWidth,i.naturalHeight]")==size
   art=approved.evaluate("""e=>{const stage=e.querySelector('.v150-stage').getBoundingClientRect(),set=e.querySelector('.v150-set').getBoundingClientRect(),b=e.querySelector('.v150-bottle').getBoundingClientRect(),flower={x:set.left+set.width*.72,y:set.top+set.height*.39},c=e.querySelector('.atelier-copy').getBoundingClientRect();return {stage:[stage.left,stage.top,stage.right,stage.bottom],bottle:[b.left,b.top,b.right,b.bottom],flower,copy:[c.left,c.top,c.right,c.bottom],set:[set.width,set.height],bottleVisibleWidth:Math.max(0,Math.min(b.right,stage.right)-Math.max(b.left,stage.left)),sourceVisible:getComputedStyle(e.querySelector('.atelier-visual>img')).visibility!=='hidden'&&getComputedStyle(e.querySelector('.atelier-visual>img')).display!=='none'}}""")
   assert art['bottleVisibleWidth']>=art['bottle'][2]-art['bottle'][0]-2,art
   assert art['stage'][0]<=art['flower']['x']<=art['stage'][2] and art['stage'][1]<=art['flower']['y']<=art['stage'][3],art
   assert abs(art['set'][0]/art['set'][1]-1260/522)<.035,art
   assert not art['sourceVisible'],art
   if w<1050: assert art['copy'][1]>=art['stage'][3]-2,art
   assert approved.locator('.atelier-link').is_visible()
   assert approved.evaluate("(e)=>e.scrollWidth<=e.clientWidth+2")
   data['approved_botanical_reference']=art
   approved.screenshot(path=f'qa-r6-{w}-approved-botanical-reference.png',animations='disabled')
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R46: verify distinct native product in automatic post-deploy platform audit.
assert sha(p)==m['index_sha256']
m.update(native_product_scene_revision='r40-distinct-introduction-not-hidden-opening')
r.write_text(json.dumps(m,indent=2)+'\n')


# R54 original campaign media from Aesop_Proposal_Revised.pdf page 4.
# The verified assets can be added independently to assets/campaign-native.
# Do not invent resolution or upscale a thumbnail if the originals are absent.
assert sha(p)==m['index_sha256']
campaign_originals=[
 ('e5c4bf2ca0d38e655dd8.jpg','campaign-shanghai.jpeg',990,1265,'c477dcdd708d59cb894245c594958bd7de47e11dac99a20267f55e005539849b'),
 ('3be01d9f591d4bb2ef14.jpg','campaign-sisterhood.jpeg',2048,1150,'c492b5c05a23442a9b5a2fac4c1b9edf8f3dc68f3a0c6b26093bc29273506eb0'),
 ('be411f914dcb6084a72a.jpg','campaign-malaysia.jpeg',411,735,'c673675a54ec593832eb223da400045f26be09a3672f58b5664585d406b7c3aa')]
campaign_dir=Path('assets/campaign-native')
campaign_present=[(campaign_dir/name).is_file() for old,name,w,h,digest in campaign_originals]
assert all(campaign_present),'Production integration requires all three verified original campaign images'
if all(campaign_present):
 s=p.read_text(encoding='utf-8')
 for old,name,w,h,digest in campaign_originals:
  source=campaign_dir/name
  assert sha(source)==digest,(name,'Unexpected source bytes')
  actual=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','json',str(source)]))['streams'][0]
  assert (actual['width'],actual['height'])==(w,h),(name,actual)
  assert 'media/'+old in s,(old,'Original campaign link missing')
  # The runtime presentation reconstructs campaign cards from legacy URLs.
  # Keep the archived thumbnail separately; serve the exact native JPEG
  # at both the canonical name and the legacy generated media address.
  legacy=site/'media'/old
  assert legacy.is_file(),old
  archived=site/'media'/('archived-campaign-thumbnail-'+old)
  archived.write_bytes(legacy.read_bytes())
  for destination in [site/'media'/name,legacy]:
   destination.write_bytes(source.read_bytes())
   assert sha(destination)==digest,(destination,'Native asset not written')
  s=s.replace('media/'+old,'media/'+name)
 p.write_text(s,encoding='utf-8')
 m.update(index_sha256=sha(p),campaign_source_revision='pdf-native-three-images-verified',campaign_original_dimensions={name:[w,h] for old,name,w,h,digest in campaign_originals})
else:
 m.update(campaign_source_revision='original-thumbnail-fallback-assets-not-yet-uploaded')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
r.write_text(json.dumps(m,indent=2)+'\n')

# Campaign exhibition: user-approved penultimate mockup, three large original
# campaign illustrations across the desktop, with every original caption and
# bullet retained. Intentional display enlargement, not claimed super-resolution.
assert sha(p)==m['index_sha256']
campaign_scale=r"""<style id="r50-campaign-presentation-scale">
#web-story #wl-4.r25-library-panel{background:#faf9f6!important;color:#292823!important;padding-inline:clamp(14px,2.8vw,44px)!important}
#web-story #wl-4 .visual-scene{display:block!important;width:100%!important;max-width:none!important;min-width:0!important;margin-inline:auto!important;background:transparent!important;color:#292823!important}
#web-story #wl-4 .visual-scene .visual-heading{color:#292823!important;max-width:none!important;margin-bottom:8px!important}
#web-story #wl-4 .visual-scene :is(h1,h2,h3,h4,p,li,.visual-heading,.visual-copy){color:#292823!important;text-shadow:none!important;opacity:1!important}
#web-story #wl-4.r25-library-panel::before,#web-story #wl-4.r25-library-panel::after,#web-story #wl-4 .visual-scene::before,#web-story #wl-4 .visual-scene::after{background-image:none!important;animation:none!important}
#web-story #wl-4 .r21-panel-gallery{background:transparent!important}
#web-story #wl-4 .r21-panel-gallery{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:clamp(8px,1.25vw,18px)!important;width:100%!important;max-width:none!important;margin-top:clamp(12px,2vw,26px)!important;align-items:stretch!important}
#web-story #wl-4 .r21-panel-gallery .r21-panel{grid-column:auto!important;align-items:stretch!important;justify-content:flex-start!important;gap:10px!important;padding:clamp(7px,1vw,14px)!important;background:#fff!important;border:1px solid #c8c1b5!important;color:#292823!important}
#web-story #wl-4 .r21-panel-gallery .r21-panel :is(a,button,div,span):has(>img){width:100%!important;max-width:none!important;min-width:0!important;height:auto!important;max-height:none!important;min-height:0!important;aspect-ratio:auto!important;box-sizing:border-box;display:block!important;padding:0!important;overflow:visible!important}
#web-story #wl-4 .r21-panel-gallery .r21-panel :is(a,button,div,span):has(>img){height:clamp(170px,23vw,330px)!important;display:flex!important;align-items:center!important;justify-content:center!important;background:#f7f5f0!important}
#web-story #wl-4 .r21-panel-gallery .r21-panel img{display:block!important;width:100%!important;max-width:100%!important;height:100%!important;max-height:100%!important;min-height:0!important;aspect-ratio:auto!important;object-fit:contain!important;object-position:center!important;margin:0!important;padding:0!important;filter:none!important;transform:none!important;image-rendering:auto!important}
@media(max-width:699px){#web-story #wl-4 .r21-panel-gallery .r21-panel :is(a,button,div,span):has(>img){height:auto!important;min-height:0!important}#web-story #wl-4 .r21-panel-gallery .r21-panel img{height:auto!important;width:auto!important;max-width:100%!important;max-height:450px!important;margin-inline:auto!important}}
#web-story #wl-4 .r21-panel-gallery .r21-panel figcaption{color:#292823!important;padding-top:10px!important;margin-top:0!important;line-height:1.45!important}
#web-story #wl-4 .r21-panel-gallery .r21-panel :is(figcaption,figcaption *,h3,h4,p,ul,li){color:#292823!important;text-shadow:none!important;opacity:1!important;border-top-color:#c8c1b5!important}
@media(max-width:699px){#web-story #wl-4 .r21-panel-gallery{grid-template-columns:minmax(0,1fr)!important;gap:14px!important}#web-story #wl-4 .r21-panel-gallery .r21-panel{padding:10px!important}}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',campaign_scale+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),campaign_presentation_revision='r54-aligned-native-proportion-media-mounts')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   exhibition=page.locator('#wl-4 .r21-panel-gallery')
   assert exhibition.locator('.r21-panel').count()==3
   assert page.locator('#wl-4').evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(250, 249, 246)'
   assert page.locator('#wl-4 .visual-heading').evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   for card in exhibition.locator('.r21-panel').all():
    assert card.evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(255, 255, 255)'
    assert card.locator('figcaption').evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
    im=card.locator('img')
    im.evaluate("(i)=>{i.loading='eager';return i.decode()}")
    geometry=card.evaluate('''c=>{const i=c.querySelector('img'),r=i.getBoundingClientRect(),b=c.getBoundingClientRect();return {image:[r.width,r.height],card:b.width,native:[i.naturalWidth,i.naturalHeight],fit:getComputedStyle(i).objectFit,source:i.getAttribute('src'),caption:c.textContent.trim()}}''')
    assert min(geometry['native'])>0 and min(geometry['image'])>0 and geometry['image'][0]<=geometry['card']+1,geometry
    if w>=700: assert geometry['image'][0]>=geometry['card']*.89,geometry
    else: assert abs((geometry['image'][0]/geometry['image'][1])/(geometry['native'][0]/geometry['native'][1])-1)<.035,geometry
    assert geometry['fit']=='contain' and len(geometry['caption'])>25,geometry
    if page.evaluate("async()=> (await (await fetch('release.json')).json()).campaign_source_revision==='pdf-native-three-images-verified'"):
     expected={'campaign-shanghai.jpeg':[990,1265],'campaign-sisterhood.jpeg':[2048,1150],'campaign-malaysia.jpeg':[411,735],'e5c4bf2ca0d38e655dd8.jpg':[990,1265],'3be01d9f591d4bb2ef14.jpg':[2048,1150],'be411f914dcb6084a72a.jpg':[411,735]}
     hashes={'campaign-shanghai.jpeg':'c477dcdd708d59cb894245c594958bd7de47e11dac99a20267f55e005539849b','campaign-sisterhood.jpeg':'c492b5c05a23442a9b5a2fac4c1b9edf8f3dc68f3a0c6b26093bc29273506eb0','campaign-malaysia.jpeg':'c673675a54ec593832eb223da400045f26be09a3672f58b5664585d406b7c3aa'}
     hashes.update({'e5c4bf2ca0d38e655dd8.jpg':hashes['campaign-shanghai.jpeg'],'3be01d9f591d4bb2ef14.jpg':hashes['campaign-sisterhood.jpeg'],'be411f914dcb6084a72a.jpg':hashes['campaign-malaysia.jpeg']})
     source_name=geometry['source'].split('/')[-1]
     assert source_name in expected and geometry['native']==expected[source_name],geometry
     served=im.evaluate('''async i=>{const response=await fetch(i.currentSrc||i.src,{cache:'no-store'});if(!response.ok)throw Error(response.status);const b=await response.arrayBuffer(),digest=await crypto.subtle.digest('SHA-256',b);return Array.from(new Uint8Array(digest),x=>x.toString(16).padStart(2,'0')).join('')}''')
     assert served==hashes[source_name],(w,source_name,served)
     print('R60 decoded original Campaign bytes verified:',w,source_name,geometry['native'],served,flush=True)
    assert card.evaluate("e=>e.scrollWidth<=e.clientWidth+2"),geometry
    print('R51 white original campaign exhibit:',w,geometry,flush=True)
   grid=exhibition.evaluate('''e=>[...e.querySelectorAll('.r21-panel')].map(c=>{const r=c.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})''')
   if w>=700:
    mounts=exhibition.locator('.r21-panel').evaluate_all('''cards=>cards.map(c=>{const i=c.querySelector('img').getBoundingClientRect(),t=c.querySelector('figcaption').getBoundingClientRect();return {top:i.top,height:i.height,caption:t.top}})''')
    assert max(x['top'] for x in mounts)-min(x['top'] for x in mounts)<=2 and max(x['height'] for x in mounts)-min(x['height'] for x in mounts)<=2 and max(x['caption'] for x in mounts)-min(x['caption'] for x in mounts)<=3,mounts
    assert len(set(round(r[1]) for r in grid))==1 and grid[0][2]<=grid[1][0]+1 and grid[1][2]<=grid[2][0]+1,grid
   else:
    assert grid[0][3]<=grid[1][1]+1 and grid[1][3]<=grid[2][1]+1,grid
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   page.locator('#wl-4').evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
   page.screenshot(path=f'qa-r6-{w}-r51-white-campaign-presentation.png')
"""
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')


# R47: restore the full original photographic composition rather than a
# cropped stage surrounded by stretched, low-resolution textile borders.
# The fixed photo coordinate system keeps all original motion layers aligned.
assert sha(p)==m['index_sha256']
frame_realism=r"""<style id="r47-photographic-frame">
@media(min-width:1050px){
#web-story #art-catalogue{padding-left:clamp(20px,2.6vw,48px)!important;padding-right:clamp(20px,2.6vw,48px)!important;background:#292e22!important}
#web-story #art-catalogue .ac-edges{background-image:linear-gradient(90deg,#1b1f16,#292e22 4%,#292e22 96%,#1b1f16)!important;background-size:100% 100%!important;background-position:center!important;opacity:1!important}
#web-story #art-catalogue .ac-hero{min-height:0!important;height:auto!important;aspect-ratio:1672/941!important}
#web-story #art-catalogue .ac-hero .ac-scene{inset:0!important;overflow:hidden!important}
#web-story #art-catalogue .ac-hero .r7-frame{position:absolute!important;left:50%!important;top:50%!important;width:100%!important;height:auto!important;aspect-ratio:1672/941!important;transform:translate(-50%,-50%)!important}
#web-story #art-catalogue .ac-hero .r7-frame .ac-concept-scene{object-fit:contain!important}
#web-story #art-catalogue .ac-hero .ac-copy{padding-top:clamp(32px,6.2vw,102px)!important;padding-bottom:50px!important}
#web-story #art-catalogue .ac-hero:before{background:linear-gradient(90deg,#17130d82 0%,#17130d38 22%,transparent 42%),linear-gradient(0deg,#18150f45,transparent 15%)!important}
}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',frame_realism+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),photographic_frame_revision='r47-uncropped-original-photography-candidate',photographic_frame_status='preserve original aspect ratio and fixed photo coordinates; desktop decorative textiles replaced by neutral architectural edges')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   if w>=1050:
    hero.scroll_into_view_if_needed()
    full=hero.evaluate('''e=>{const scene=e.querySelector('.ac-scene').getBoundingClientRect(),f=e.querySelector('.r7-frame').getBoundingClientRect(),i=e.querySelector('.ac-concept-scene'),p=i.getBoundingClientRect(),map=(x,y)=>({x:f.left+f.width*x/1672,y:f.top+f.height*y/941}),within=(x,y)=>{const a=map(x,y);return a.x>=scene.left+1&&a.x<=scene.right-1&&a.y>=scene.top+1&&a.y<=scene.bottom-1};return {frame:[f.left,f.top,f.right,f.bottom],scene:[scene.left,scene.top,scene.right,scene.bottom],aspect:p.width/p.height,fit:getComputedStyle(i).objectFit,source:[i.naturalWidth,i.naturalHeight],reader:within(720,590),bottle:within(1230,580),book:within(860,670),rightCandle:within(1610,775),leftCandle:within(475,759),edges:getComputedStyle(document.querySelector('#art-catalogue .ac-edges')).backgroundImage}}''')
    assert full['source']==[1672,941] and abs(full['aspect']-1672/941)<.015 and full['fit']=='contain',full
    assert all(full[k] for k in ['reader','bottle','book','rightCandle','leftCandle']),full
    assert all(abs(a-b)<=3 for a,b in zip(full['frame'],full['scene'])),full
    assert 'url(' not in full['edges'],full
    page.screenshot(path=f'qa-r6-{w}-r47-complete-photographic-frame.png')
    print('R47 original photography crop and candle clearance:',w,full,flush=True)
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')



# Restore the original light editorial palette for the user's screenshot:
# Voices in Every Neighborhood (wl-7), not the entire site or navigation.
assert sha(p)==m['index_sha256']
voices_light=r"""<style id="voices-original-light">
#web-story #wl-7.r25-library-panel{background:#faf9f6!important;color:#292823!important;isolation:isolate}
#web-story #wl-7.r25-library-panel::before,#web-story #wl-7.r25-library-panel::after{background-image:none!important;animation:none!important}
#web-story #wl-7.r25-library-panel :is(.visual-scene,.atelier-campaign,.atelier-tiles,.atelier-copy,.visual-copy){background:transparent!important;color:#292823!important}
#web-story #wl-7.r25-library-panel :is(.visual-scene,.atelier-campaign)::before,#web-story #wl-7.r25-library-panel :is(.visual-scene,.atelier-campaign)::after{background-image:none!important;animation:none!important}
#web-story #wl-7.r25-library-panel :is(h1,h2,h3,h4,p,li,.visual-heading,.atelier-title,.group-narrative,.atelier-words){color:#292823!important;opacity:1!important;text-shadow:none!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel,#web-story #wl-7 .r21-panel-gallery .r41-book-panel{background:#fff!important;color:#292823!important;border-color:#c8c1b5!important;box-shadow:none!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel :is(figcaption,figcaption *,a,.atelier-tile-title,.group-narrative){color:#292823!important;opacity:1!important;text-shadow:none!important;border-top-color:#c8c1b5!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel .atelier-tile-image,#web-story #wl-7 .r41-book-panel .atelier-tile-image{background:#f7f5f0!important;border-color:#d4cec3!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel a:focus-visible{outline:2px solid #665947!important;outline-offset:3px}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'voices-original-light' not in s
p.write_text(s.replace('</body>',voices_light+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),voices_palette_revision='original-warm-white-all-viewports')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   voices=page.locator('#wl-7')
   voices.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
   assert voices.evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(250, 249, 246)'
   assert voices.evaluate("e=>getComputedStyle(e.querySelector('h1,h2,h3')).color")=='rgb(41, 40, 35)'
   assert voices.locator('.r21-panel-gallery .r21-panel').count()==3
   assert voices.locator('.r41-book-panel img').evaluate("i=>i.getAttribute('src').endsWith('v200-library-panorama.webp')")
   for card in voices.locator('.r21-panel-gallery .r21-panel').all():
    assert card.evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(255, 255, 255)'
    assert card.locator('figcaption').evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   page.screenshot(path=f'qa-r6-{w}-voices-original-light.png')
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# R47: the previous screenshot pairs revealed no meaningful pixel motion
# on small screens. Put the existing photographic shadow on the actual
# native product image, not the empty chapter corner. Never animate text.
assert sha(p)==m['index_sha256']
product_light=r"""<style id="r47-product-photographic-light">
#web-story #intro .atelier-product .atelier-visual.r47-light-receiver{position:relative!important;isolation:isolate;overflow:hidden}
#web-story #intro .r47-photo-shadow{position:absolute;pointer-events:none;z-index:4;overflow:hidden;opacity:.33;mix-blend-mode:multiply;mask-image:radial-gradient(ellipse at 83% 12%,#000 0%,#000c 25%,#0005 55%,transparent 82%);-webkit-mask-image:radial-gradient(ellipse at 83% 12%,#000 0%,#000c 25%,#0005 55%,transparent 82%)}
#web-story #intro .r47-photo-shadow>span{position:absolute;inset:-14%;background:url('media/v240-dapple-shadow.webp') center/cover no-repeat;animation:r47-photo-breeze 13.7s ease-in-out infinite alternate;animation-play-state:paused;transform-origin:83% 12%}
#web-story #intro .r47-photo-shadow[data-active=true]>span{animation-play-state:running}
@keyframes r47-photo-breeze{0%{transform:translate(-5%,-1%) rotate(-1.1deg);opacity:.66}31%{transform:translate(-1%,.5%) rotate(-.35deg);opacity:.82}62%{transform:translate(3.8%,-.7%) rotate(1.2deg);opacity:.95}100%{transform:translate(1.5%,1.2%) rotate(.2deg);opacity:.73}}
@media(prefers-reduced-motion:reduce){#web-story #intro .r47-photo-shadow>span{animation:none!important;transform:none!important;opacity:.76}}
</style><script id="r47-product-photographic-light-script">
(()=>{const boot=()=>{
const box=document.querySelector('#intro .atelier-product .atelier-visual'),img=box?.querySelector(':scope > img');if(!box||!img||box.querySelector('.r47-photo-shadow'))return;
box.classList.add('r47-light-receiver');const shadow=document.createElement('span');shadow.className='r47-photo-shadow';shadow.setAttribute('aria-hidden','true');shadow.dataset.active='false';shadow.append(document.createElement('span'));box.append(shadow);
const media=matchMedia('(prefers-reduced-motion: reduce)');let visible=false;
const layout=()=>{const b=box.getBoundingClientRect(),r=img.getBoundingClientRect();if(!img.naturalWidth||!r.width||!r.height)return;const ratio=Math.min(r.width/img.naturalWidth,r.height/img.naturalHeight),w=img.naturalWidth*ratio,h=img.naturalHeight*ratio;Object.assign(shadow.style,{left:(r.left-b.left+(r.width-w)/2-box.clientLeft)+'px',top:(r.top-b.top+(r.height-h)/2-box.clientTop)+'px',width:w+'px',height:h+'px'})};
const sync=()=>{shadow.dataset.active=String(visible&&!document.hidden&&!media.matches&&document.documentElement.dataset.aesoapPageActive!=='false')};
if('IntersectionObserver'in window)new IntersectionObserver(es=>{visible=es[0].isIntersecting;sync()},{threshold:0.08}).observe(box);else{visible=true;sync()}
if('ResizeObserver'in window){const ro=new ResizeObserver(layout);ro.observe(box);ro.observe(img)}else addEventListener('resize',layout,{passive:true});
img.addEventListener('load',layout);document.addEventListener('visibilitychange',sync);media.addEventListener?media.addEventListener('change',sync):media.addListener(sync);addEventListener('pageshow',sync);addEventListener('pagehide',()=>shadow.dataset.active='false');layout();sync()
};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot()})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',product_light+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),optical_motion_revision='r47-native-photo-light-receiver-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert q.count(anchor)==1
gate="""   receiver=page.locator('#intro .atelier-product .atelier-visual')
   receiver.scroll_into_view_if_needed()
   shadow=receiver.locator('.r47-photo-shadow')
   page.wait_for_function("()=>{const e=document.querySelector('#intro .r47-photo-shadow');return e?.dataset.active==='true'&&e.getBoundingClientRect().width>60}")
   assert shadow.is_visible()
   layer=shadow.locator(':scope > span')
   bounds=shadow.bounding_box();vp=page.viewport_size
   x=max(0,bounds['x']);y=max(0,bounds['y'])
   clip={'x':x,'y':y,'width':min(vp['width'],bounds['x']+bounds['width'])-x,'height':min(vp['height'],bounds['y']+bounds['height'])-y}
   assert clip['width']>60 and clip['height']>60,clip
   receiver.evaluate("e=>{e.__r47Paused=e.getAnimations({subtree:true}).map(a=>[a,a.playState]);for(const [a] of e.__r47Paused)a.pause()}")
   images=[]
   for k,t in enumerate([0,8500]):
    layer.evaluate("(e,t)=>{const a=e.getAnimations()[0];a.currentTime=t}",t)
    name=f'qa-r6-{w}-r47-photo-light-{k}.png'
    page.screenshot(path=name,clip=clip)
    images.append(name)
   import subprocess
   rgb=[subprocess.check_output(['ffmpeg','-v','error','-i',n,'-f','rawvideo','-pix_fmt','rgb24','-']) for n in images]
   assert len(rgb[0])==len(rgb[1]) and len(rgb[0])>10000
   count=sum(max(abs(a-b) for a,b in zip(rgb[0][i:i+3],rgb[1][i:i+3]))>=3 for i in range(0,len(rgb[0]),3))
   fraction=count/(len(rgb[0])/3)
   delta=sum(abs(a-b) for a,b in zip(*rgb))/len(rgb[0])
   assert fraction>=.01 and delta>=.12,(w,fraction,delta)
   assert delta<12,(w,delta,'Unnaturally large global change')
   print('R47 actual product photograph pixel movement:',w,fraction,delta,flush=True)
   receiver.evaluate("e=>{for(const [a,s] of e.__r47Paused)if(s==='running')a.play();delete e.__r47Paused}")
   hero.scroll_into_view_if_needed()
   page.wait_for_function("()=>document.querySelector('#intro .r47-photo-shadow').dataset.active==='false'")
   assert layer.evaluate("(e)=>getComputedStyle(e).animationPlayState")=='paused'
"""
q=q.replace(anchor,gate+anchor)
qa.write_text(q,encoding='utf-8')



# Global original warm-white art direction. Paint UI surfaces only; do not
# grade, recolor, remove or replace original photographs, SVG optics or video.
assert sha(p)==m['index_sha256']
warm_white=r"""<style id="original-warm-white-sitewide">
html:has(body.delivery-v77.web-first:not(.vdeck-on)),body.delivery-v77.web-first:not(.vdeck-on){background:#faf9f6!important;color:#292823!important}
#web-story{--r9-paper:#faf9f6;--r9-ink:#292823;--r9-line:#c8c1b5;background:#faf9f6!important;color:#292823!important}
html body.delivery-v77.web-first:not(.vdeck-on)>header,html body.delivery-v77.web-first:not(.vdeck-on)>header.r22-pin{background:#faf9f6!important;color:#292823!important;border-bottom-color:#d4cec3!important;box-shadow:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
html body.delivery-v77.web-first:not(.vdeck-on)>header :is(a,button,span,.logo,.brand){color:#292823!important;text-shadow:none!important}
html body.delivery-v77.web-first:not(.vdeck-on)>header .r22-control:is(:hover,:focus-visible){background:#eeeae2!important;border-color:#c8c1b5!important}
#web-story #art-catalogue,#web-story #art-catalogue .ac-edges{background:#faf9f6!important;color:#292823!important}
#web-story :is(#site-opening,#intro,#compare,#retail,#parody,#value,#reviews,#audience),#web-story section.r25-library-panel,#web-story #art-catalogue :is(#ac-craft,#ac-compare,#ac-library,#ac-finale){background:#faf9f6!important;color:#292823!important}
#web-story :is(#wl-1,#wl-2,#wl-3,#wl-4,#wl-5,#wl-6,#wl-7,#wl-8,#wl-9,#wl-10,#wl-11).r25-library-panel{background:#faf9f6!important;color:#292823!important}
#web-story section.r25-library-panel::before,#web-story section.r25-library-panel::after,#web-story #art-catalogue #ac-library::before,#web-story #art-catalogue #ac-library::after{background:none!important;animation:none!important}
#web-story :is(#intro,#compare,#retail,#parody,#value,#reviews,#audience,.r25-library-panel) :is(.visual-scene,.atelier-campaign,.atelier-tiles,.atelier-copy,.visual-copy,.vd-main,.vd-copy,.atelier-product){background:transparent!important;color:#292823!important}
#web-story #compare.compare-consolidated .vd-main.compare{background:#faf9f6!important;color:#292823!important}
#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel :is(.visual-scene,.atelier-campaign)::before,#web-story :is(#wl-4,#wl-5,#wl-7).r25-library-panel :is(.visual-scene,.atelier-campaign)::after{background:none!important;animation:none!important}
#web-story :is(#intro,#compare,#retail,#parody,#value,#reviews,#audience,.r25-library-panel) :is(h1,h2,h3,h4,p,li,figcaption,.visual-heading,.atelier-title,.group-narrative,.atelier-words){color:#292823!important;text-shadow:none!important}
#web-story #art-catalogue :is(#ac-craft,#ac-compare,#ac-library,#ac-finale) :is(h1,h2,h3,h4,p,li,figcaption,.ac-kicker,.ac-price){color:#292823!important;text-shadow:none!important}
#web-story #art-catalogue #ac-library .ac-editorial p:not(.ac-kicker),#web-story #art-catalogue #ac-library .r20-reading-study figcaption{color:#292823!important}
#web-story #art-catalogue #ac-library .ac-editorial,#web-story #art-catalogue #ac-library .r20-reading-study{background:transparent!important;color:#292823!important}
#web-story #site-opening .atelier-hero{background:#faf9f6!important}
@media(max-width:1049px){#web-story #site-opening .atelier-hero>.atelier-copy{background:#faf9f6!important;color:#292823!important}#web-story #site-opening .atelier-hero>.atelier-copy :is(h1,h2,p,.atelier-title,.atelier-words){color:#292823!important;text-shadow:none!important}}
#web-story #art-catalogue :is(.ac-credit,.ac-bandcopy){background:transparent!important;color:#292823!important}
#web-story .r21-panel-gallery .r21-panel,#web-story :is(#wl-4,#wl-5,#wl-7) .r21-panel-gallery .r21-panel,#web-story #wl-7 .r21-panel-gallery .r41-book-panel{background:#fff!important;color:#292823!important;border-color:#c8c1b5!important;box-shadow:none!important}
#web-story .r21-panel-gallery .r21-panel :is(figcaption,figcaption *,a,.atelier-tile-title,.group-narrative){color:#292823!important;border-top-color:#c8c1b5!important;text-shadow:none!important}
#web-story #wl-7 .r41-book-panel .atelier-tile-image,#web-story .r21-panel-gallery .r21-panel .atelier-tile-image{background:#f7f5f0!important;border-color:#d4cec3!important}
#web-story #art-catalogue #ac-craft .ac-gallery a,#web-story #art-catalogue #ac-craft .ac-gallery a:has(img[src$="v180-texture-concept.webp"]){background:#fff!important;color:#292823!important;border-color:#c8c1b5!important}
#web-story #art-catalogue #ac-craft .ac-gallery a>span:not(.ac-cinema-light),#web-story #art-catalogue #ac-craft .ac-gallery a>span:not(.ac-cinema-light) small{background:transparent!important;color:#292823!important;border-color:#c8c1b5!important}
#web-story #art-catalogue #ac-compare .ac-plinth,#web-story #art-catalogue #ac-compare .ac-feature .ac-plinth{background:#fff!important;color:#292823!important;border-top-color:#a99c87!important}
#web-story #art-catalogue #ac-compare .ac-plinth :is(h3,h4,p,span,small,strong){color:#292823!important}
#web-story #art-catalogue #ac-craft .ac-gallery img,#web-story #intro img[src$="native-product-ritual.webp"],#web-story .r25-library-panel .atelier-visual img{background:#f7f5f0!important}
#web-story #wl-11.r25-library-panel .atelier-visual{background:#f7f5f0!important}
#web-story #parody .v279-controls{background:#faf9f6!important;color:#292823!important;border-color:#c8c1b5!important}
#web-story #parody .v279-controls button{background:#fff!important;color:#292823!important;border-color:#c8c1b5!important}
body.delivery-v77.web-first:not(.vdeck-on) :is(footer,#r8-bag-dialog,#r12-product-dialog,#r22-account-dialog,#aesoap-material-dialog){background:#faf9f6!important;color:#292823!important;border-color:#c8c1b5!important}
body.delivery-v77.web-first:not(.vdeck-on) footer :is(a,p,h1,h2,h3,h4,small,span){color:#292823!important;text-shadow:none!important}
#r12-product-dialog .r12-photo,#r12-product-dialog .r12-close{background:#f7f5f0!important;color:#292823!important}
#web-story #art-catalogue :is(#ac-craft,#ac-compare,#ac-library,#ac-finale) a:not(.r22-final-shop),#web-story .r25-library-panel a{color:#292823!important}
#web-story :is(.r21-panel-gallery,.ac-gallery) a:focus-visible{outline:2px solid #665947!important;outline-offset:3px}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'original-warm-white-sitewide' not in s
p.write_text(s.replace('</body>',warm_white+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),sitewide_palette_revision='warm-white-editorial-surfaces-all-viewports')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
# Update the one former dark product-plinth color expectation to the new
# explicitly requested palette. Keep all other layout and media checks.
old="   assert exhibition.locator('.ac-feature .ac-plinth').evaluate(\"(e)=>getComputedStyle(e).backgroundColor\")=='rgb(61, 72, 48)'"
assert q.count(old)==1
q=q.replace(old,old.replace('rgb(61, 72, 48)','rgb(255, 255, 255)'))
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   palette=page.evaluate("()=>{const ids=['site-opening','intro','compare','retail','parody','value','reviews','audience','ac-craft','ac-compare','ac-library','ac-finale',...Array.from({length:11},(_,i)=>'wl-'+(i+1))];return ids.map(id=>{const e=document.getElementById(id);return {id,bg:e&&getComputedStyle(e).backgroundColor}})}")
   assert all(x['bg']=='rgb(250, 249, 246)' for x in palette),palette
   assert page.locator('body > header').evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(250, 249, 246)'
   for cid in ['intro','ac-library','wl-4','wl-7','wl-11']:
    target=page.locator('#'+cid)
    target.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
    page.screenshot(path=f'qa-r6-{w}-warm-white-{cid}.png')
   data['warm_white_surfaces']=palette
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')



# Correct the presenter name requested by the user across the assembled
# website, including stored templates, speaker metadata and runtime copy.
# Keep the original archived release bytes, film, captions and layouts intact.
assert sha(p)==m['index_sha256']
s=p.read_text(encoding='utf-8')
name_pattern=re.compile(r'\bMinji(?:\s+|&nbsp;|&#160;|\\u00a0)Kim\b',re.IGNORECASE)
def correct_presenter(match):
 old=match.group(0)
 return 'MINJI JUNG' if old.isupper() else 'minji jung' if old.islower() else 'Minji Jung'
s,corrected=name_pattern.subn(correct_presenter,s)
assert not name_pattern.search(s)
assert 'Minji Jung' in s
p.write_text(s,encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),presenter_name_revision='minji-jung',presenter_name_replacements=corrected)
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   assert page.evaluate("()=>!(/Minji\\\\s+Kim/i.test(document.body.innerText))")
   assert page.evaluate("()=>!Array.from(document.querySelectorAll('[data-speaker]')).some(e=>/Minji\\\\s+Kim/i.test(e.dataset.speaker||''))")
   assert page.locator('#wl-3').evaluate("e=>/Minji\\\\s+Jung/i.test(e.innerText)||/Minji\\\\s+Jung/i.test(e.dataset.speaker||'')")
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# R40 smooth-browsing gate: sample actual painted scroll-frame intervals
# during short traversals of three representative sections with effects
# enabled. Conservative CI floor, not a promise of device-specific 60fps.
assert sha(p)==m['index_sha256']
s=p.read_text(encoding='utf-8')
smooth_css="""<style id="r40-scroll-performance">
/* Avoid costly offscreen filter layers while retaining the approved image. */
#web-story .ac-hero:not([data-r7-active=true]) .r7-frame *,
#web-story .r20-reading-study:not(.r20-reading-active) .r22-page,
#web-story .r20-reading-study:not(.r20-reading-active) .r22-candle-light{animation-play-state:paused!important}
/* R45: measured R42 bottleneck: three >1.2M pixel filtered/ blended
   surfaces and 20px sticky backdrop blur. Use the already-lit original
   photographic plate during desktop scroll; retain the full optical
   composition on idle and do not touch media or interactive controls. */
@media(min-width:1050px){
html[data-aesoap-scrolling=true] body.delivery-v77.web-first:not(.vdeck-on)>header{backdrop-filter:none!important;-webkit-backdrop-filter:none!important;background:#faf9f6!important}
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r8-scene #window-light,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r8-scene .r24-reader-receiver,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .ac-hero .ac-photo-shadow{display:none!important}
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r8-scene #candle-sources{mix-blend-mode:normal!important}
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r8-scene #r9-insect{filter:none!important}
}
/* Keep the currently painted composition while scrolling; resume only
   decorative motion after a short idle interval. Video, navigation and
   functional controls are not affected. */
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r7-frame,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r7-frame *,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r7-frame::before,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r7-frame::after,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .ac-photo-shadow,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .ac-photo-shadow::before,
html[data-aesoap-scrolling=true] #web-story #art-catalogue .ac-photo-shadow::after,
html[data-aesoap-scrolling=true] #web-story .r11-leaf-shadow::before,
html[data-aesoap-scrolling=true] #web-story .r20-reading-study *,
html[data-aesoap-scrolling=true] #web-story #site-opening .v150-stage,
html[data-aesoap-scrolling=true] #web-story #intro .r47-photo-shadow>span,
html[data-aesoap-scrolling=true] #web-story #site-opening .v150-stage *{animation-play-state:paused!important}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto!important}}
</style><script id="r41-scroll-idle-budget">
(()=>{'use strict';const root=document.documentElement;let timer=0;function settle(){if(timer)clearTimeout(timer);timer=0;if(root.dataset.aesoapScrolling==='true'){delete root.dataset.aesoapScrolling;window.dispatchEvent(new Event('aesoap-scroll-settled'))}}function scrolling(){if(document.hidden)return;if(root.dataset.aesoapScrolling!=='true')root.dataset.aesoapScrolling='true';if(timer)clearTimeout(timer);timer=setTimeout(settle,180)}window.addEventListener('scroll',scrolling,{passive:true});document.addEventListener('visibilitychange',()=>{if(document.hidden)settle()});window.addEventListener('pagehide',settle);window.addEventListener('pageshow',settle);})();
</script>"""
assert s.count('</body>')==1
p.write_text(s.replace('</body>',smooth_css+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),scroll_performance_revision='r55-warm-white-optical-scroll-budget')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   perf=[]
   for cid in ['ac-home','site-opening','intro','ac-library']:
    section=page.locator('#'+cid)
    section.evaluate("(e)=>e.scrollIntoView({block:'start',behavior:'instant'})")
    sample=page.evaluate("""async(id)=>{const e=document.getElementById(id),root=document.scrollingElement,origin=root.scrollTop,distance=Math.min(760,Math.max(150,root.scrollHeight-innerHeight-origin)),frames=[],tasks=[];let pausedFrames=0,opticalState=null,observer=null;if(window.PerformanceObserver&&PerformanceObserver.supportedEntryTypes?.includes('longtask')){observer=new PerformanceObserver(l=>tasks.push(...l.getEntries().map(x=>x.duration)));observer.observe({entryTypes:['longtask']})}await new Promise(resolve=>{let start=null,last=null;function step(now){if(start===null){start=now;last=now;requestAnimationFrame(step);return}const t=now-start;frames.push(now-last);if(document.documentElement.dataset.aesoapScrolling==='true'){pausedFrames++;if(opticalState===null&&innerWidth>=1050&&id==='ac-home'){const d=selector=>getComputedStyle(document.querySelector(selector)).display;opticalState={header:getComputedStyle(document.querySelector('body > header')).backdropFilter,window:d('#window-light'),receiver:d('.r24-reader-receiver'),shadow:d('.ac-photo-shadow'),headerBackground:getComputedStyle(document.querySelector('body > header')).backgroundColor,photo:document.querySelector('.r7-frame .ac-concept-scene').naturalWidth}}}last=now;window.scrollTo({top:origin+distance*Math.min(1,t/1250),behavior:'instant'});if(t<1250)requestAnimationFrame(step);else resolve()}requestAnimationFrame(step)});if(observer){tasks.push(...observer.takeRecords().map(x=>x.duration));observer.disconnect()}const sorted=frames.slice().sort((a,b)=>a-b);return {section:id,samples:frames.length,p50:sorted[Math.floor((sorted.length-1)*.5)],p95:sorted[Math.floor((sorted.length-1)*.95)],max:Math.max(...frames),slow:frames.filter(x=>x>50).length,pausedFrames,opticalState,longTasks:tasks,scrollDistance:root.scrollTop-origin}}""",cid)
    assert sample['samples']>=25 and sample['p95']<=50 and sample['slow']<=max(3,int(sample['samples']*.12)),(w,sample)
    assert sample['scrollDistance']>=100 and max(sample['longTasks'] or [0])<=300,(w,sample)
    assert sample['pausedFrames']>=sample['samples']-4,(w,sample)
    page.wait_for_function("()=>document.documentElement.dataset.aesoapScrolling!=='true'",timeout=3000)
    if w>=1050 and cid=='ac-home':
     state=sample['opticalState']
     assert state and state['header']=='none' and state['headerBackground']=='rgb(250, 249, 246)' and all(state[key]=='none' for key in ['window','receiver','shadow']) and state['photo']>=1600,state
     assert page.locator('#window-light').evaluate("(e)=>getComputedStyle(e).display")!='none'
     assert page.locator('.r24-reader-receiver').evaluate("(e)=>getComputedStyle(e).display")!='none'
     assert page.locator('.ac-photo-shadow').first.evaluate("(e)=>getComputedStyle(e).display")!='none'

    perf.append(sample)
    print('R40 actual scroll frame budget:',w,json.dumps(sample),flush=True)
   data['scroll_frame_budget']=perf
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')



# R43: wait for real scroll delivery and actual decorative motion recovery.
# A scroll event can arrive a frame after scrollIntoView returns, so do
# not treat the absence of the flag in that instant as proof of recovery.
assert sha(p)==m['index_sha256']
q=qa.read_text(encoding='utf-8')
lines=q.splitlines(keepends=True)
out=[]
settles=0
recoveries=0
for line in lines:
 if line.lstrip().startswith('#'):
  out.append(line);continue
 indent=line[:len(line)-len(line.lstrip())]
 # Preserve all original assertions; add a bounded real-style wait before
 # any direct assertion of an actively playing decorative animation.
 match=re.match(r"""^(\s*)assert (.+?)\.evaluate\((["'])(.*?)\3\)\s*==\s*(["'])running\5\s*$""",line.rstrip('\n'))
 if match and 'animationPlayState' in match.group(4):
  locator=match.group(2)
  out.append(indent+'from playwright.sync_api import expect\n')
  out.append(indent+'expect('+locator+').to_have_css("animation-play-state","running",timeout=5000)\n')
  recoveries+=1
 out.append(line)
 if ('.scroll_into_view_if_needed()' in line or ('scrollIntoView(' in line and '.evaluate(' in line)) and line.strip().endswith(')'):
  # The cold-entry checks use fresh, after the earlier page is closed.
  # Apply the wait to the actual page owning the scrolled locator.
  owner='fresh' if 'fresh.locator(' in line else 'page'
  out.append(indent+owner+'.evaluate("()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))")\n')
  out.append(indent+owner+'.wait_for_function("()=>document.documentElement.dataset.aesoapScrolling!==\\x27true\\x27",timeout=5000)\n')
  settles+=1
assert settles>=10 and recoveries>=4,(settles,recoveries)
q=''.join(out)
qa.write_text(q,encoding='utf-8')
compile(q,str(qa),'exec')
m.update(scroll_lifecycle_qa_revision='r52-page-owned-motion-recovery')
r.write_text(json.dumps(m,indent=2)+'\n')


# R51: actual R50 screenshot review shows hard empty wings around narrow
# image strips, an intrinsically blurred window crop, and a nearly black
# texture. Use the one genuinely legible botanical photo as a complete
# restrained editorial inset. Preserve the two redundant source files in
# the archive; their former decorative slots become architectural rules.
assert sha(p)==m['index_sha256']
for name in ['r9-blossom.webp','r9-foreground.webp','v240-dapple-shadow.webp']:
 assert (site/'media'/name).is_file(),name
botanical_insets="""<style id="r51-botanical-editorial-restraint">
#web-story #art-catalogue .r9-botanical{position:relative!important;box-sizing:border-box!important;isolation:isolate;overflow:hidden!important;pointer-events:none;background:none!important;line-height:0}
#web-story #art-catalogue .r9-botanical::after{display:none!important}
#web-story #art-catalogue .r9-botanical.r9-blossom{display:block!important;width:min(100%,672px)!important;max-width:672px!important;height:auto!important;aspect-ratio:672/248!important;margin:clamp(12px,2vw,28px) auto!important;padding:0!important;border:1px solid #736d53!important}
#web-story #art-catalogue .r9-botanical.r9-blossom .r9-photo{display:block!important;position:relative!important;inset:auto!important;width:100%!important;max-width:100%!important;height:100%!important;object-fit:contain!important;object-position:center!important;filter:none!important;transform:none!important;animation:none!important;opacity:1!important;mask-image:none!important;-webkit-mask-image:none!important}
#web-story #art-catalogue .r9-botanical:is(.r9-foreground,.r9-shadows){display:block!important;width:100%!important;max-width:100%!important;height:1px!important;min-height:1px!important;margin:0!important;padding:0!important;border:0!important;background:#736d53!important}
#web-story #art-catalogue .r9-botanical:is(.r9-foreground,.r9-shadows) .r9-photo{display:none!important;animation:none!important}
</style>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',botanical_insets+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),botanical_interlude_revision='r51-botanical-editorial-restraint',botanical_retired_decorative_sources=['r9-foreground.webp','v240-dapple-shadow.webp'])
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks='''   interludes=[]
   for kind,size in [('blossom',[672,248]),('foreground',[360,360]),('shadows',[640,320])]:
    band=page.locator('.r9-botanical.r9-'+kind)
    assert band.count()==1 and band.is_visible()
    im=band.locator('.r9-photo')
    im.evaluate("(i)=>{i.loading='eager';return i.decode()}")
    actual=im.evaluate("""i=>{const r=i.getBoundingClientRect(),s=getComputedStyle(i),b=i.parentElement.getBoundingClientRect();return {native:[i.naturalWidth,i.naturalHeight],width:r.width,height:r.height,bandWidth:b.width,bandHeight:b.height,scale:Math.min(r.width/i.naturalWidth,r.height/i.naturalHeight),fit:s.objectFit,display:s.display,filter:s.filter,animation:s.animationName}}""")
    assert actual['native']==size,actual
    if kind=='blossom':
     assert actual['display']!='none' and actual['width']>100 and actual['height']>35 and actual['scale']<=1.01,actual
     assert actual['fit']=='contain' and actual['filter']=='none' and actual['animation']=='none',actual
     assert abs(actual['bandWidth']-actual['width'])<=3 and abs(actual['bandHeight']-actual['height'])<=3,actual
     assert abs(actual['width']/actual['height']-672/248)<=.04,actual
     band.scroll_into_view_if_needed()
     band.screenshot(path=f'qa-r6-{w}-r51-complete-botanical.png')
    else:
     assert actual['display']=='none' and actual['bandHeight']<=2,actual
    assert band.evaluate("e=>getComputedStyle(e,'::after').display")=='none'
    interludes.append(actual)
   assert page.locator('#ac-library .r20-reading-study svg').is_visible()
   data['native_botanical_interludes']=interludes
   print('R51 complete botanical inset and restrained separators:',w,json.dumps(interludes),flush=True)
'''
q=q.replace(anchor,checks+anchor)
qa.write_text(q,encoding='utf-8')
compile(q,str(qa),'exec')



# Finish light editorial detail: legacy high-specificity dark-theme text,
# image-edge shading and cropped evidence images must not survive the new
# warm-white UI. Exclude cinematic hero plates and motion layers.
assert sha(p)==m['index_sha256']
editorial_finish=r"""<style id="warm-white-editorial-detail">
#web-story #intro .atelier-product .atelier-copy,
#web-story #intro .atelier-product .atelier-copy :is(.atelier-kicker,.atelier-title,.atelier-words,.atelier-credit,.atelier-link,.atelier-rule){color:#292823!important;text-shadow:none!important}
#web-story #intro .atelier-product .atelier-copy :is(.atelier-kicker,.atelier-credit,.atelier-link){opacity:1!important}
#web-story #intro .atelier-product .atelier-visual::after,
#web-story section.r25-library-panel .atelier-visual::after{background:none!important}
#web-story #intro .atelier-product .atelier-visual,
#web-story section.r25-library-panel .atelier-visual{background:#f7f5f0!important}
#web-story #intro .atelier-product .atelier-visual>img,
#web-story section.r25-library-panel .atelier-visual img,
#web-story section.r25-library-panel .visual-gallery img,
#web-story section.r25-library-panel .atelier-tile-image img,
#web-story #art-catalogue #ac-craft .ac-gallery img,
#web-story #art-catalogue #ac-library .ac-editorial img{object-fit:contain!important;object-position:center!important}
#web-story section.r25-library-panel :is(.atelier-kicker,.atelier-credit,.visual-kicker,.visual-keywords,.atelier-campaign-head){color:#292823!important;text-shadow:none!important}
#web-story section.r25-library-panel :is(.atelier-copy,.visual-copy,.atelier-campaign-head,.r21-panel-gallery){min-width:0;overflow-wrap:break-word}
#web-story section.r25-library-panel :is(.atelier-credit,.visual-gallery figcaption,.r21-panel figcaption){line-height:1.55!important;opacity:1!important}
#web-story #art-catalogue #ac-library .ac-editorial a:focus-visible,
#web-story #intro .atelier-product .atelier-copy a:focus-visible,
#web-story section.r25-library-panel a:focus-visible{outline:2px solid #665947!important;outline-offset:3px}
@media(max-width:599px){
#web-story section.r25-library-panel :is(.visual-heading,.atelier-title){overflow-wrap:break-word;max-width:100%!important}
#web-story section.r25-library-panel :is(.visual-gallery,.atelier-tiles){min-width:0;max-width:100%}
#web-story section.r25-library-panel :is(.visual-gallery figcaption,.r21-panel figcaption){font-size:clamp(13px,3.7vw,16px)!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'warm-white-editorial-detail' not in s
p.write_text(s.replace('</body>',editorial_finish+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),editorial_detail_revision='warm-white-contrast-and-native-image-fit')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   # Check actual computed colors and image fitting, not just CSS presence.
   detail=page.locator('#intro .atelier-product .atelier-copy')
   assert detail.locator('.atelier-title').evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   for part in detail.locator('.atelier-kicker,.atelier-credit,.atelier-link').all():
    if part.is_visible(): assert part.evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   images=page.evaluate("()=>Array.from(document.querySelectorAll('#intro .atelier-product .atelier-visual>img,section.r25-library-panel .atelier-visual img,section.r25-library-panel .visual-gallery img,section.r25-library-panel .atelier-tile-image img,#ac-craft .ac-gallery img,#ac-library .ac-editorial img')).filter(i=>i.getBoundingClientRect().width>0&&i.getBoundingClientRect().height>0&&getComputedStyle(i).visibility!=='hidden').map(i=>({src:i.getAttribute('src'),fit:getComputedStyle(i).objectFit}))")
   assert len(images)>=10 and all(i['fit']==('scale-down' if i['src']=='media/v24-closing.jpg' else 'contain') for i in images),images
   data['editorial_image_fit']=images
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   page.locator('#intro').evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
   page.screenshot(path=f'qa-r6-{w}-warm-white-product-detail.png')
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# R53: sitewide image integrity. Preserve original photo aspect ratios,
# including on the narrow/mobile entry where the hero is intentionally
# art-directed by cropping the enclosing frame, never by stretching pixels.
# Editorial images show their whole source; approved decorative cover crops
# remain proportionate. Do not change photo source files or movie tracks.
assert sha(p)==m['index_sha256']
ratio_style=r"""<style id="r53-sitewide-image-proportions">
#web-story #art-catalogue .ac-hero .r7-frame .ac-concept-scene{object-fit:contain!important}
#web-story :is(.atelier-visual,.atelier-tile-image,.visual-gallery,.r21-panel-gallery,.ac-exhibition,.ac-gallery,.ac-editorial) img:not(.r9-photo):not(.v150-set):not(.v150-bottle),
body :is(#r12-product-dialog,#aesoap-material-dialog,#r8-bag-dialog) img{object-fit:contain!important;object-position:center!important}
#web-story img[data-r53-fit=contain],body img[data-r53-fit=contain]{object-fit:contain!important;object-position:center!important}
/* R57 production failure #255: retain the complete original Library image. */
#web-story #wl-1.r25-library-panel .atelier-visual img[src$="v24-library.jpg"]{object-fit:contain!important;object-position:center!important;transform:none!important;scale:none!important}
/* Measured R53 regression: legacy Campaign selectors override contain. */
#web-story #wl-7 .r21-panel-gallery .r21-panel img:is([src$="v24-care.jpg"],[src$="v24-share.jpg"]){display:block!important;object-fit:contain!important;object-position:center!important;width:auto!important;height:auto!important;max-width:100%!important;max-height:none!important;min-height:0!important;aspect-ratio:auto!important;transform:none!important;scale:none!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel .atelier-tile-image:has(img:is([src$="v24-care.jpg"],[src$="v24-share.jpg"])){height:auto!important;min-height:0!important;max-height:none!important;aspect-ratio:auto!important;display:flex!important;align-items:center!important;justify-content:center!important;overflow:visible!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel img[src$="v24-care.jpg"]{max-width:min(100%,207px)!important}
#web-story #wl-7 .r21-panel-gallery .r21-panel img[src$="v24-share.jpg"]{max-width:min(100%,213px)!important}

</style><script id="r53-image-proportion-guard">
(()=>{'use strict';const root=document.querySelector('#web-story');if(!root)return;
const inspect=i=>{if(!(i instanceof HTMLImageElement)||!i.naturalWidth||!i.naturalHeight)return;
const s=getComputedStyle(i),libraryPhoto=i.matches('#web-story #wl-1 .atelier-visual img[src$="v24-library.jpg"]');if(s.objectFit==='fill'||libraryPhoto){i.dataset.r53Fit='contain';i.style.setProperty('object-fit','contain','important');if(libraryPhoto)i.style.setProperty('object-position','center','important')}};
const scan=n=>{if(n instanceof HTMLImageElement)inspect(n);if(n.querySelectorAll)n.querySelectorAll('img').forEach(inspect)};
const boot=()=>{scan(document.body);document.addEventListener('load',e=>{if(e.target instanceof HTMLImageElement)inspect(e.target)},true);new MutationObserver(records=>{for(const r of records)for(const n of r.addedNodes)if(n.nodeType===1)scan(n)}).observe(document.body,{childList:true,subtree:true})};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot();
})();
</script>"""
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1
p.write_text(s.replace('</body>',ratio_style+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),image_proportion_revision='r57-verified-native-and-svg-aspect',image_proportion_policy='no stretching; whole editorial images; intentionally cropped photographic background planes preserve source aspect')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
gate="""   # Inspect decoded image content boxes and CSS scaling, not simply the
   # bounding-box aspect: a contain image may legitimately be letterboxed.
   # Scroll each chapter so lazy media receives a real layout and load.
   for node in page.locator('#web-story section[id]:visible').all():
    node.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
    page.evaluate("()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))")
    page.wait_for_function("()=>document.documentElement.dataset.aesoapScrolling!==\x27true\x27",timeout=5000)
    node.locator('img:visible').evaluate_all("async ns=>{for(const i of ns){i.loading='eager';await i.decode()}}")
   media_ratio=page.evaluate('''()=>{const result=[];for(const i of document.images){const r=i.getBoundingClientRect(),s=getComputedStyle(i);if(!r.width||!r.height||s.visibility==='hidden'||!i.checkVisibility?.({checkOpacity:true,checkVisibilityCSS:true}))continue;const n=x=>parseFloat(x)||0,w=i.clientWidth-n(s.paddingLeft)-n(s.paddingRight),h=i.clientHeight-n(s.paddingTop)-n(s.paddingBottom);if(w<=0||h<=0)continue;const nw=i.naturalWidth,nh=i.naturalHeight,fit=s.objectFit;let sx=w/nw,sy=h/nh;if(fit==='contain'||fit==='cover'||fit==='scale-down'||fit==='none'){let k=fit==='cover'?Math.max(sx,sy):fit==='none'?1:fit==='scale-down'?Math.min(1,sx,sy):Math.min(sx,sy);sx=sy=k}let tx=1,ty=1,rotated=false;for(let el=i;el&&el!==document.body;el=el.parentElement){const cs=getComputedStyle(el);if(cs.transform!=='none'){const t=new DOMMatrixReadOnly(cs.transform),x=Math.hypot(t.a,t.b),y=Math.hypot(t.c,t.d);tx*=x;ty*=y;if(Math.abs(t.a*t.c+t.b*t.d)>Math.max(.001,x*y*.015))rotated=true}if(cs.scale&&cs.scale!=='none'){const a=cs.scale.split(' ').map(Number);if(a.every(Number.isFinite)){tx*=a[0];ty*=a[1]??a[0]}}}result.push({src:(i.currentSrc||i.src).startsWith('data:')?'inline image':(i.currentSrc||i.src).split('/').pop(),chapter:i.closest('section[id]')?.id||'ui',native:[nw,nh],box:[w,h],fit,loaded:i.complete&&nw>0,anisotropy:Math.abs(sx*tx/(sy*ty)-1),shear:rotated,editorial:!!i.closest('.r21-panel-gallery,.ac-exhibition,.ac-gallery,.ac-editorial,.atelier-tile-image')&&!i.matches('.r9-photo,.v150-set,.v150-bottle')})}return result}''')
   assert len(media_ratio)>=15,(w,media_ratio)
   failures=[x for x in media_ratio if not x['loaded'] or x['anisotropy']>.025 or x['shear'] or (x['editorial'] and x['fit'] not in ['contain','scale-down','none'])]
   assert not failures,(w,failures)
   # Require the complete original Campaign assets at native scale.
   for name,dims in [('v24-care.jpg',[207,194]),('v24-share.jpg',[213,194])]:
    photo=page.locator('#wl-7 .r21-panel-gallery img[src$="'+name+'"]')
    assert photo.count()==1,(w,name,photo.count())
    actual=photo.evaluate("i=>{const r=i.getBoundingClientRect();return {size:[r.width,r.height],native:[i.naturalWidth,i.naturalHeight],fit:getComputedStyle(i).objectFit}}")
    assert actual['native']==dims and actual['fit']=='contain',actual
    assert actual['size'][0]<=dims[0]+1 and abs((actual['size'][0]/actual['size'][1])/(dims[0]/dims[1])-1)<.025,(w,name,actual)
    print('R54 complete Campaign photo at native proportions:',w,name,actual,flush=True)
   svg_ratio=page.evaluate('''()=>[...document.querySelectorAll('#web-story svg image')].filter(i=>{const href=i.getAttribute('href')||i.getAttribute('xlink:href')||'';return /home-reading-plate-r7|r38-reference-hand-|r39-|r47-/.test(href)}).map(i=>({src:(i.getAttribute('href')||i.getAttribute('xlink:href')).split('/').pop(),mode:i.getAttribute('preserveAspectRatio')||'xMidYMid meet',parent:i.ownerSVGElement.getAttribute('preserveAspectRatio')||'xMidYMid meet'}))''')
   assert len(svg_ratio)>=2,(w,svg_ratio)
   assert all(not i['mode'].startswith('none') and not i['parent'].startswith('none') for i in svg_ratio),(w,svg_ratio)
   data['native_svg_photo_proportions']=svg_ratio

   data['sitewide_image_proportions']=media_ratio
   print('R53 all visible decoded image proportions:',w,len(media_ratio),json.dumps(media_ratio),flush=True)
   for cid in ['ac-home','intro','compare','ac-craft','ac-library','wl-4','wl-5','wl-7','wl-11']:
    panel=page.locator('#'+cid)
    panel.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
    page.evaluate("()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))")
    page.wait_for_function("()=>document.documentElement.dataset.aesoapScrolling!==\x27true\x27",timeout=5000)
    page.screenshot(path=f'qa-r6-{w}-r53-proportions-{cid}.png')
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
"""
# Older WebKit lacks checkVisibility; zero-area/hidden ancestors are filtered
# separately, so the audit stays useful instead of returning zero images.
gate=gate.replace("!i.checkVisibility?.({checkOpacity:true,checkVisibilityCSS:true})","(i.checkVisibility&&!i.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}))")
q=q.replace(anchor,gate+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# R59: R58 desktop scroll p95 66.6ms exceeded the unchanged 50ms gate.
# During active desktop scrolling only, suppress extra masked photographic
# candle/hand patches, not the original photo or the complete media. Keep
# timelines paused rather than destroying the SVG animation objects.
assert sha(p)==m['index_sha256']
scroll_native_plate=r"""<style id="r59-scroll-native-plate">
@media(min-width:1050px){
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r8-scene :is(.r39-light-layer,.r22-page){visibility:hidden!important;pointer-events:none!important}
html[data-aesoap-scrolling=true] #web-story #art-catalogue .r8-scene :is(.r39-flame,.r39-light-receiver,.r38-pose){filter:none!important;visibility:hidden!important;animation-play-state:paused!important}
}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',scroll_native_plate+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),scroll_patch_revision='r59-native-photographic-plate-during-scroll')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
old="headerBackground:getComputedStyle(document.querySelector('body > header')).backgroundColor,photo:"
new="headerBackground:getComputedStyle(document.querySelector('body > header')).backgroundColor,patches:[...document.querySelectorAll('#art-catalogue .r8-scene .r39-light-layer,#art-catalogue .r8-scene .r22-page')].map(e=>getComputedStyle(e).visibility),plateVisible:getComputedStyle(document.querySelector('.r7-frame .ac-concept-scene')).visibility,photo:"
assert q.count(old)==1
q=q.replace(old,new)
anchor="     assert page.locator('#window-light').evaluate"
assert q.count(anchor)==1
checks="""     assert len(state['patches'])>=2 and all(x=='hidden' for x in state['patches']) and state['plateVisible']=='visible',state
     restored=page.locator('#art-catalogue .r8-scene .r39-light-layer,#art-catalogue .r8-scene .r22-page').evaluate_all("ns=>ns.map(e=>getComputedStyle(e).visibility)")
     assert len(restored)>=2 and all(x=='visible' for x in restored),restored
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')



# Minji's contrast feedback: light ink only on the dark photographic hero;
# retain dark ink on the separate warm-white mobile opening copy.
assert sha(p)==m['index_sha256']
minji_contrast=r"""<style id="minji-text-contrast">
#web-story #art-catalogue #ac-home.ac-hero .ac-copy :is(h1,.ac-deck,.ac-kicker),
#web-story #art-catalogue .ac-hero .ac-copy :is(h1,.ac-deck,.ac-kicker){color:#fffff0!important;opacity:1!important;text-shadow:0 1px 3px #17130d,0 2px 12px #17130dcc!important}
@media(min-width:1050px){
#web-story #site-opening .atelier-hero>.atelier-copy :is(.atelier-title,.atelier-words,.atelier-kicker,.atelier-credit){color:#fffff0!important;opacity:1!important;text-shadow:0 1px 3px #17130d,0 2px 12px #17130dcc!important}
/* Localized matte behind the left-hand copy; keep the right-hand photo untouched. */
#web-story #art-catalogue .ac-hero::before{background:linear-gradient(90deg,rgba(23,19,13,.72) 0%,rgba(23,19,13,.72) 34%,rgba(23,19,13,0) 52%),linear-gradient(0deg,#18150f45,transparent 15%)!important}
}
@media(max-width:1049px){
#web-story #site-opening .atelier-hero>.atelier-copy :is(.atelier-title,.atelier-words,.atelier-kicker,.atelier-credit){color:#292823!important;opacity:1!important;text-shadow:none!important}
}
#web-story #wl-5.r25-library-panel #visual-wl-heading-5,
#web-story #wl-5.r25-library-panel .visual-scene .visual-heading,
#web-story #wl-5 #visual-wl-heading-5{color:#161616!important;opacity:1!important;text-shadow:none!important}
#web-story #wl-5.r25-library-panel :is(.visual-eyebrow,.visual-kicker,.visual-keywords,.visual-v18-evidence,.visual-copy p,.r21-panel figcaption){color:#292823!important;opacity:1!important;text-shadow:none!important}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'id="minji-text-contrast"' not in s
p.write_text(s.replace('</body>',minji_contrast+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),text_contrast_revision='minji-ivory-hero-local-matte-dark-audience-v2')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   hero_title=page.locator('#art-catalogue .ac-hero .ac-copy h1')
   assert hero_title.evaluate("e=>getComputedStyle(e).color")=='rgb(255, 255, 240)'
   for part in page.locator('#art-catalogue .ac-hero .ac-copy :is(.ac-deck,.ac-kicker)').all():
    if part.is_visible(): assert part.evaluate("e=>getComputedStyle(e).color")=='rgb(255, 255, 240)'
   opening_copy=page.locator('#site-opening .atelier-hero>.atelier-copy')
   if w<=1049 and opening_copy.is_visible():
    for part in opening_copy.locator(':is(.atelier-title,.atelier-words,.atelier-kicker,.atelier-credit)').all():
     if part.is_visible(): assert part.evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   hero_title.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
   page.screenshot(path=f'qa-r6-{w}-ivory-hero-contrast.png')
   audience_heading=page.locator('#wl-5 #visual-wl-heading-5')
   assert audience_heading.inner_text().strip()=='What audiences say.'
   assert audience_heading.evaluate("e=>getComputedStyle(e).color")=='rgb(22, 22, 22)'
   assert page.locator('#wl-5').evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(250, 249, 246)'
   for part in page.locator('#wl-5.r25-library-panel :is(.visual-eyebrow,.visual-kicker,.visual-keywords,.visual-v18-evidence,.visual-copy p,.r21-panel figcaption)').all():
    if part.is_visible(): assert part.evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   audience_heading.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
   page.screenshot(path=f'qa-r6-{w}-audience-heading-contrast.png')
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Beier's classroom route follows the spoken Business Proposal, without
# changing the existing chapter order or inserting a second film player.
assert sha(p)==m['index_sha256']
presentation_route=r"""<style id="beier-presentation-route-style">
#web-story #intro #beier-presentation-route{width:100%;min-width:0;max-width:100%;margin:20px 0 0;padding:0;border-block:1px solid #c8c1b5;background:#faf9f6;color:#292823}
#web-story #intro #beier-presentation-route>summary{min-height:44px;display:list-item;padding:12px 0;box-sizing:border-box;cursor:pointer;font:600 14px/1.55 Arial,sans-serif;color:#292823!important;letter-spacing:.02em}
#web-story #intro #beier-presentation-route ol{list-style:none;display:block;margin:0 0 14px;padding-inline-start:0;text-align:left}
#web-story #intro #beier-presentation-route li{display:list-item;color:#292823!important;font:400 15px/1.55 Georgia,serif;margin:0 0 8px;overflow-wrap:anywhere}
#web-story #intro #beier-presentation-route li a{display:inline-flex;align-items:center;min-height:44px;max-width:100%;color:#292823!important;text-decoration:underline;text-underline-offset:3px;white-space:normal}
#web-story #intro #beier-presentation-route :is(summary,a):focus-visible{outline:2px solid #665947!important;outline-offset:3px}
#web-story .beier-route-return{display:block;width:100%;max-width:100%;box-sizing:border-box;padding:12px 0;color:#292823!important;background:#faf9f6;font:600 14px/1.5 Arial,sans-serif;text-align:left}
#web-story .beier-route-return a{display:inline-flex;align-items:center;min-height:44px;max-width:100%;color:#292823!important;text-decoration:underline;text-underline-offset:3px;white-space:normal}
#web-story .beier-route-return a:focus-visible{outline:2px solid #665947!important;outline-offset:3px}
#web-story #beier-presentation-route{scroll-margin-top:100px}
</style>
<script id="beier-presentation-route-js">
(()=>{'use strict';
 function install(){
  const host=document.querySelector('#intro .atelier-product .atelier-copy');
  if(!host||document.getElementById('beier-presentation-route'))return;
  const route=[["01 A Library for Women (opening)","#ac-home","Good morning, everyone. Our project connects everyday care with women’s stories. I’ll begin with the business idea."],["02 Material in Details","#ac-craft","Notice the amber bottle, the simple label, and the packaging. Design is part of the customer experience."],["03 Five Hand Washes","#ac-compare","These five products have a similar purpose, but their prices are very different. We’ll compare the numbers shortly."],["04 A Library for Women (reading scene)","#ac-library","The reading space shows how a brand can connect everyday care with culture and community."],["05 Everyday Ritual","#ac-finale","This is the idea behind our proposal: making an ordinary routine feel more meaningful."],["06 The art of everyday ritual.","#site-opening","Now, let’s look at the business side of Aesoap."],["07 The art of the everyday.","#intro","Why are people willing to pay more for hand soap? It’s not just about the soap. It’s also about design, branding, and customer experience."],["08 Five hand washes. Very different prices.","#compare","In our example, Aesop costs $49 for 500 milliliters, or $9.80 per 100 milliliters — about 17 times Softsoap’s unit price. A higher price doesn’t necessarily mean better quality."],["09 The store is part of the product.","#retail","The store matters too. Its design and atmosphere can make shopping feel like an experience, not just a purchase."],["10 What makes soap feel premium?","#parody","To explain this idea, I made a short video. [Play the video — 48.55 seconds.] As we can see, branding affects how customers see value."],["11 Why pay more?","#value","My suggestion is to focus on product design, packaging, and customer experience. We need to give people a real reason to pay more."],["12 What do real buyers say?","#reviews","Customer feedback helps us understand what people value and what could be improved."],["13 Three audience hypotheses.","#audience","Our potential customers care about personal care, design, and quality of life. We can reach them through social media and creative marketing. We want to make handwashing a more enjoyable part of everyday life."],["14 Aesop. — handoff","#wl-2","That’s all for my part. Now, I’ll hand it over to Minji. Thank you."]];
  const visible=href=>{const e=document.getElementById(href.slice(1));return e&&e.getClientRects().length&&!e.closest('[hidden],[inert]')&&getComputedStyle(e).visibility==='visible'};
  const fallback={'#value':['#ac-craft','#intro'],'#compare':['#ac-compare'],'#wl-2':['#wl-1']};
  const resolve=href=>[href,...(fallback[href]||[])].find(visible);
  const details=document.createElement('details');details.id='beier-presentation-route';
  const title=document.createElement('summary');title.textContent='Beier Hu · page-by-page presentation script';details.append(title);
  const list=document.createElement('ol');
  let backNav;
  const clearReturn=()=>{if(backNav){backNav.remove();backNav=null}};
  const showReturn=href=>{
   clearReturn();
   const target=document.getElementById(href.slice(1));if(!target||!visible(href))return;
   const mount=target.querySelector('.atelier-product .atelier-copy,.ac-bandcopy,.vd-copy,.vd-market-copy,.visual-scene>div')||target;
   backNav=document.createElement('div');backNav.className='beier-route-return';
   const back=document.createElement('a');back.href='#beier-presentation-route';back.textContent='Return to presentation guide';
   back.addEventListener('click',()=>{details.open=true;clearReturn();requestAnimationFrame(()=>title.focus({preventScroll:true}))});
   backNav.append(back);mount.prepend(backNav);
  };
  for(const [label,href,cue] of route){
   const item=document.createElement('li'),lead=document.createElement(href?'a':'strong');lead.textContent=label;
   if(href){
    lead.dataset.presentationTarget=href;
    const initial=resolve(href);if(initial)lead.href=initial;else lead.setAttribute('aria-disabled','true');
    lead.addEventListener('click',e=>{const dest=resolve(href);if(!dest){e.preventDefault();return}lead.href=dest;lead.removeAttribute('aria-disabled');if(dest!=='#wl-2'&&dest!=='#wl-1')showReturn(dest);else clearReturn()});
   }
   const script=document.createElement('p');script.textContent=cue;script.style.cssText='margin:0 0 12px;line-height:1.5';item.append(lead,script);list.append(item);
  }
  details.append(list);host.append(details);
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install,{once:true});else install();
 window.addEventListener('load',install,{once:true});
})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'id="beier-presentation-route-js"' not in s
p.write_text(s.replace('</body>',presentation_route+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),speaker_route_revision='beier-fourteen-page-cues-v3')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   guide=page.locator('#beier-presentation-route')
   assert guide.count()==1
   assert not guide.evaluate("e=>e.open")
   guide.locator('summary').click()
   assert guide.evaluate("e=>e.open")
   assert guide.locator('li').count()==14
   assert guide.locator('li > p').count()==14
   assert guide.locator('a').evaluate_all("links=>links.map(a=>a.dataset.presentationTarget)")==["#ac-home","#ac-craft","#ac-compare","#ac-library","#ac-finale","#site-opening","#intro","#compare","#retail","#parody","#value","#reviews","#audience","#wl-2"]
   assert guide.locator('a').evaluate_all("links=>links.every(a=>{const href=a.getAttribute('href'),e=href&&document.querySelector(href);return e&&e.getClientRects().length&&!e.closest('[hidden],[inert]')})")
   guide.locator('a[data-presentation-target="#parody"]').click()
   assert page.locator('#parody .beier-route-return a').count()==1
   page.locator('#parody .beier-route-return a').click()
   assert guide.evaluate("e=>e.open")
   assert page.locator('.beier-route-return').count()==0
   assert guide.locator('summary').evaluate("e=>getComputedStyle(e).color")=='rgb(41, 40, 35)'
   guide.locator('summary').click()
   assert not guide.evaluate("e=>e.open")
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Verify the hand timeline follows scroll and page lifecycle gates, not just CSS.
assert sha(p)==m['index_sha256']
m.update(home_motion_lifecycle_revision='scroll-visibility-bfcache-safari-v2')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   home=page.locator('#art-catalogue .ac-hero')
   home.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero .r22-page')?.dataset.r38Playing==='true'")
   page.evaluate("()=>document.documentElement.dataset.aesoapScrolling='true'")
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero .r22-page')?.dataset.r38Playing==='false'")
   page.evaluate("()=>{delete document.documentElement.dataset.aesoapScrolling;window.dispatchEvent(new Event('aesoap-scroll-settled'))}")
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero .r22-page')?.dataset.r38Playing==='true'")
   page.evaluate("()=>window.dispatchEvent(new Event('pagehide'))")
   assert home.locator('.r22-page').evaluate("e=>e.dataset.r38Playing")=='false'
   page.evaluate("()=>window.dispatchEvent(new Event('pageshow'))")
   page.wait_for_function("()=>document.querySelector('#art-catalogue .ac-hero .r22-page')?.dataset.r38Playing==='true'")
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Motion-quality gate: keep existing original-frame, clearance and lifecycle
# checks. Require decoded hand assets before playback; no invented FPS claim.
assert sha(p)==m['index_sha256']
m.update(butterfly_motion_revision='continuous-51-knot-flight-synchronized-wingbeat',reading_decode_revision='shared-four-pose-decode-and-phase-lock')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   page.wait_for_function("()=>Array.from(document.querySelectorAll('.r22-page[data-r38-source=reference]')).length>=2&&Array.from(document.querySelectorAll('.r22-page[data-r38-source=reference]')).every(e=>e.dataset.r38Ready==='true')")
   assert page.locator('#r9-insect .r9-near').evaluate("e=>getComputedStyle(e).animationDuration")=='0.16s'
   assert page.locator('#r9-insect .r9-far').evaluate("e=>getComputedStyle(e).animationDelay")=='-0.008s'
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Ensure all native reading pose timelines have a common phase after resume.
assert sha(p)==m['index_sha256']
m.update(reading_phase_revision='shared-decode-master-phase-on-resume')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   for sel in ['#art-catalogue .ac-hero','.r20-reading-study']:
    area=page.locator(sel)
    area.scroll_into_view_if_needed()
    page.wait_for_function("(sel)=>document.querySelector(sel+' .r22-page').dataset.r38Playing==='true'",arg=sel)
    phases=area.locator('.r22-page').evaluate("g=>g.getAnimations({subtree:true}).filter(a=>/^r38-(reference-cycle|pose[1-4])$/.test(a.animationName||'')).map(a=>Number(a.currentTime))")
    assert len(phases)==5 and max(phases)-min(phases)<=35,(sel,phases)
    print('R38 synchronized source-frame clocks:',w,sel,phases,flush=True)
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Opening direction: show the stable photographic plate and readable text
# before adding decorative motion. One entry only; never block navigation.
assert sha(p)==m['index_sha256']
opening=r"""<style id="aesoap-directed-opening">
html[data-aesoap-opening=still] #web-story #art-catalogue .ac-hero :is(.r7-frame,.r7-frame *,.ac-photo-shadow),
html[data-aesoap-opening=still] #web-story #art-catalogue .ac-hero .ac-photo-shadow::before,
html[data-aesoap-opening=still] #web-story #art-catalogue .ac-hero .ac-photo-shadow::after,
html[data-aesoap-opening=light] #web-story #art-catalogue .ac-hero #r9-insect,
html[data-aesoap-opening=light] #web-story #art-catalogue .ac-hero #r9-insect *,
html[data-aesoap-opening=light] #web-story #art-catalogue .ac-hero .r20-petal,
html:is([data-aesoap-opening=still],[data-aesoap-opening=light],[data-aesoap-opening=flight]) #web-story #art-catalogue .ac-hero .r22-page,
html:is([data-aesoap-opening=still],[data-aesoap-opening=light],[data-aesoap-opening=flight]) #web-story #art-catalogue .ac-hero .r22-page *{animation-play-state:paused!important}
html:is([data-aesoap-opening=still],[data-aesoap-opening=light],[data-aesoap-opening=flight]) #web-story #art-catalogue .ac-hero .r22-page{opacity:0!important}
</style><script id="aesoap-directed-opening-js">
(()=>{'use strict';const root=document.documentElement,mq=matchMedia('(prefers-reduced-motion: reduce)'),timers=[];let started=false,finished=false;
const record=window.__aesoapOpening={events:[]};
const stage=name=>{if(root.dataset.aesoapOpening!==name){root.dataset.aesoapOpening=name;record.events.push({name,at:performance.now()})}};
function finish(){if(finished)return;finished=true;timers.forEach(clearTimeout);timers.length=0;stage('complete');observer.disconnect()}
function begin(){if(started||finished)return;if(root.dataset.aesoapBoot==='failed'){finish();return}if(root.dataset.aesoapBoot!=='ready')return;started=true;record.started=performance.now();
const hero=document.querySelector('#art-catalogue .ac-hero'),r=hero?.getBoundingClientRect(),hash=location.hash;
if(mq.matches||document.hidden||(hash&&hash!=='#ac-home'&&hash!=='#site-opening')||!r||r.bottom<=0||r.top>=innerHeight){finish();return}
record.events.push({name:'still',at:record.started});
timers.push(setTimeout(()=>stage('light'),400),setTimeout(()=>stage('flight'),1100),setTimeout(finish,2300))}
const observer=new MutationObserver(begin);observer.observe(root,{attributes:true,attributeFilter:['data-aesoap-boot']});
for(const event of ['pointerdown','wheel','touchstart','keydown','hashchange','pagehide'])window.addEventListener(event,finish,{passive:true,once:true});
document.addEventListener('visibilitychange',()=>{if(document.hidden)finish()});
const preference=()=>{if(mq.matches)finish()};if(mq.addEventListener)mq.addEventListener('change',preference);else mq.addListener(preference);
window.addEventListener('pageshow',e=>{if(e.persisted)finish()});begin();
})();
</script>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',opening+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),opening_direction_revision='stable-plate-light-flight-reading-once')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="  browser.close()"
assert q.count(anchor)==1
checks="""  # Cold entry must progress in order; deep links and reduced motion must skip.
  for w,h in [(1440,900),(390,844)]:
   opening_page=browser.new_page(viewport={'width':w,'height':h},reduced_motion='no-preference')
   opening_page.goto(base+'?opening=1#ac-home',wait_until='domcontentloaded')
   opening_page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'")
   assert opening_page.locator('#ac-home h1').first.is_visible()
   assert opening_page.locator('#ac-home .ac-cta').first.is_visible()
   opening_page.wait_for_function("()=>document.documentElement.dataset.aesoapOpening==='complete'")
   stages=opening_page.evaluate("()=>window.__aesoapOpening.events")
   assert [e['name'] for e in stages]==['still','light','flight','complete'],(w,stages)
   elapsed=[e['at']-stages[0]['at'] for e in stages]
   assert elapsed[1]>=350 and elapsed[2]>=1050 and elapsed[3]>=2250,(w,elapsed)
   opening_page.screenshot(path=f'qa-r6-{w}-directed-opening.png')
   opening_page.close()
  for motion,hash in [('reduce','#ac-home'),('no-preference','#parody')]:
   skip=browser.new_page(viewport={'width':390,'height':844},reduced_motion=motion)
   skip.goto(base+'?opening-skip=1'+hash,wait_until='domcontentloaded')
   skip.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'&&document.documentElement.dataset.aesoapOpening==='complete'")
   assert not skip.evaluate("()=>window.__aesoapOpening.events.some(e=>e.name==='flight')")
   skip.close()
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Keep the URL, document and release manifest identity aligned. The revision
# string is a cache discriminator, not proof of deployment or device parity.
assert sha(p)==m['index_sha256']
assert m['entry_revision']==revision
assert p.read_text(encoding='utf-8').count('<meta name="aesoap-home-revision" content="'+revision+'">')==1
q=qa.read_text(encoding='utf-8')
anchor="  browser.close()"
assert q.count(anchor)==1
checks="""  # Simulate an old Mac bookmark while preserving its destination and tracking.
  stale=browser.new_page(viewport={'width':1280,'height':800},device_scale_factor=2)
  stale.goto(base+'?release=281-r45-entry-candidate&utm_source=mac-bookmark#parody',wait_until='domcontentloaded')
  stale.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'")
  identity=stale.evaluate("()=>({meta:document.querySelector('meta[name=aesoap-home-revision]').content,url:new URLSearchParams(location.search).get('release'),root:document.documentElement.dataset.aesoapRelease,tracking:new URLSearchParams(location.search).get('utm_source'),hash:location.hash})")
  assert identity['meta']==identity['url']==identity['root']==json.loads(Path('site/release.json').read_text())['entry_revision'],identity
  assert identity['tracking']=='mac-bookmark' and identity['hash']=='#parody',identity
  stale.close()
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Original editorial photography: use native-resolution content rather than
# expanding the small source to fill the entire high-density display box.
# Keep the image frame/layout and the approved original assets.
assert sha(p)==m['index_sha256']
clarity=r"""<style id="native-editorial-clarity">
#web-story #wl-11.r25-library-panel .atelier-visual img[src$="v24-closing.jpg"],
#web-story #retail img[src$="1f7b04b67fb21eb9dd12.jpg"],
#web-story #reviews img[src$="68ef01fa788f808569ae.jpg"],
#web-story #audience img[src$="d0a57f729c4f171d6e67.jpg"]{object-fit:scale-down!important;object-position:center!important;filter:none!important;image-rendering:auto!important}
#web-story #wl-11.r25-library-panel .atelier-visual img[src$="v24-closing.jpg"]{transform:none!important;scale:none!important}
</style>"""
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1
p.write_text(s.replace('</body>',clarity+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),image_clarity_revision='native-editorial-scale-down',image_clarity_policy='original four photographs, no artificial sharpening or enlarged source file; preserve aspect and avoid CSS enlargement')
r.write_text(json.dumps(m,indent=2)+'\n')
q=qa.read_text(encoding='utf-8')
anchor="   data['chapters']=chapters"
assert q.count(anchor)==1
checks="""   # Native image sampling: compare actual painted content, not the card box.
   for cid,filename,dims in [('wl-11','v24-closing.jpg',[244,208]),('retail','1f7b04b67fb21eb9dd12.jpg',[604,265]),('reviews','68ef01fa788f808569ae.jpg',[496,428]),('audience','d0a57f729c4f171d6e67.jpg',[596,451])]:
    im=page.locator('#'+cid+' img[src$="'+filename+'"]:visible')
    assert im.count()==1,(w,cid,im.count())
    im.evaluate("async i=>{i.loading='eager';await i.decode();i.scrollIntoView({block:'center',behavior:'instant'})}")
    native=im.evaluate("i=>{const s=getComputedStyle(i),n=x=>parseFloat(x)||0,bw=i.clientWidth-n(s.paddingLeft)-n(s.paddingRight),bh=i.clientHeight-n(s.paddingTop)-n(s.paddingBottom),k=s.objectFit==='scale-down'?Math.min(1,bw/i.naturalWidth,bh/i.naturalHeight):Math.min(bw/i.naturalWidth,bh/i.naturalHeight);return {source:[i.naturalWidth,i.naturalHeight],painted:[i.naturalWidth*k,i.naturalHeight*k],scale:k,fit:s.objectFit,filter:s.filter,dpr:devicePixelRatio}}")
    assert native['source']==dims and native['fit']=='scale-down' and native['filter']=='none' and 0<native['scale']<=1,(w,cid,native)
    print('Native editorial clarity:',w,cid,native,flush=True)
    page.screenshot(path=f'qa-r6-{w}-{cid}-native-clarity.png')
"""
q=q.replace(anchor,checks+anchor)
compile(q,str(qa),'exec')
qa.write_text(q,encoding='utf-8')


# Keep secondary images and the optional bottle study off the critical path.
import runpy
runpy.run_path('scripts/defer-secondary.py', run_name='__main__')
