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
