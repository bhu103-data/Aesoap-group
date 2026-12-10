from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
# Remove the low-resolution pixel relighting pipeline rather than covering it up.
a=s.index('<script id="v250-optical-relight"'); b=s.index('</script>',a)+9
s=s[:a]+'''<script id="v250-optical-relight">(()=>{const root=document.getElementById('art-catalogue');if(!root)return;Object.defineProperty(root,'livingEnvironment',{value:()=>({dx:0,dy:0,light:0})});})();</script>'''+s[b:]
a=s.index('<script id="v230-living-botanical-behavior"');b=s.index('</script>',a);q=s[a:b]
for old,new in [('duration=rand(3200,4600)','duration=rand(4300,6000)'),('rest=rand(2600,4400)','rest=rand(4400,7000)'),('angle=12;landings++','angle=0;landings++'),('elapsed*.025+2.3*Math.sin(elapsed*.0017)','elapsed*.022+.65*Math.sin(elapsed*.0017)'),('p.y+=Math.sin(elapsed*.009)*Math.sin(Math.PI*u)**2*.009','p.y+=Math.sin(elapsed*.004)*Math.sin(Math.PI*u)**2*.005'),('const lift=(1-f)*72','const lift=(1-f)*59'),('insect.style.setProperty(\'--ac-wing-exposure\',(1+env.light*.34).toFixed(4))','insect.style.setProperty(\'--ac-wing-exposure\',\'1\')'),('environmentBlend*(.44+Math.max(0,env.light)*.20)','environmentBlend*.20')]:
 assert q.count(old)==1,(old,q.count(old));q=q.replace(old,new)
s=s[:a]+q+s[b:]
frag='''<style id="reference-281-r6">
/* Photographic base is never resampled into a low-resolution animated canvas. */
#web-story #art-catalogue .ac-hero .ac-concept-scene{visibility:visible!important;opacity:1!important;filter:none!important;animation:none!important;transform:none!important;image-rendering:auto}
#web-story #art-catalogue .ac-hero .ac-relight-canvas,#web-story #art-catalogue .ac-hero .ac-living-light,#v281-cinematic-effects{display:none!important}
#web-story #art-catalogue .ac-hero .ac-scene:after{content:none!important;animation:none!important}
#art-catalogue .ac-hero .ac-photo-shadow{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:1;mix-blend-mode:multiply;mask-image:linear-gradient(90deg,transparent 10%,#000 32%,#000 77%,transparent 98%)}
#art-catalogue .ac-hero .ac-photo-shadow:before{content:'';position:absolute;inset:-8%;background:url('media/v240-dapple-shadow.webp') center/cover no-repeat;opacity:.10;transform:translateX(-1%);animation:ac-r6-shade 18s ease-in-out infinite alternate;animation-play-state:paused}
#art-catalogue .ac-photo-shadow[data-active="true"]:before{animation-play-state:running}
@keyframes ac-r6-shade{0%{transform:translate(-1%,.5%);opacity:.08}100%{transform:translate(1%,-.5%);opacity:.15}}
#web-story #art-catalogue .ac-butterfly{filter:none!important;width:clamp(20px,2vw,32px)!important}
#web-story #art-catalogue .ac-butterfly-shadow{filter:blur(.7px);width:12px;height:3px}
#web-story #art-catalogue .ac-butterfly-space[data-phase=rest] .ac-bf-rest{transform:none!important}
#web-story #art-catalogue .ac-hero-index{display:none!important}
@media(max-width:1049px){#web-story #art-catalogue .ac-butterfly{width:clamp(17px,4vw,27px)!important}}
@media(prefers-reduced-motion:reduce){#art-catalogue .ac-photo-shadow{display:none!important}#art-catalogue .ac-photo-shadow:before{animation:none!important}}
</style>
<script id="reference-281-r6-optical">
(()=>{function init(){const scene=document.querySelector('#art-catalogue .ac-hero .ac-scene');if(!scene||scene.querySelector('.ac-photo-shadow'))return;const layer=document.createElement('span');layer.className='ac-photo-shadow';layer.setAttribute('aria-hidden','true');scene.append(layer);let visible=false;const mq=matchMedia('(prefers-reduced-motion:reduce)');const sync=()=>layer.dataset.active=String(visible&&!document.hidden&&!mq.matches);if('IntersectionObserver'in window){new IntersectionObserver(e=>{visible=e[0].isIntersecting;sync()},{threshold:0}).observe(scene)}document.addEventListener('visibilitychange',sync);mq.addEventListener('change',sync)}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init()})();
</script>
'''
assert s.count('</body>')==1;s=s.replace('</body>',frag+'</body>');p.write_text(s,encoding='utf-8')
editorial=Path('styles/reference-281-r6-editorial.html').read_text(encoding='utf-8')
s=p.read_text(encoding='utf-8');assert s.count("</body>")==1;p.write_text(s.replace("</body>",editorial+"</body>"),encoding="utf-8")
