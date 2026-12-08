from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
assert s.count('</body>')==1 and 'website-polish-v14' in s
assert 'id="transformation"' not in s and 'price-paradox-v11.mp4' in s
css="""<style id="scroll-ritual-v15">
#ritual-scroll-cursor{position:fixed;left:0;top:0;width:52px;height:68px;z-index:100010;pointer-events:none;opacity:0;visibility:hidden;transform:translate3d(-200px,-200px,0);will-change:transform,opacity;transition:opacity .24s ease,visibility .24s;contain:layout style}
#ritual-scroll-cursor.is-active{visibility:visible;opacity:1;transition:opacity .15s ease,visibility 0s}
#ritual-scroll-cursor .ritual-bottle{width:34px;height:51px;display:block;filter:drop-shadow(0 3px 5px #21180e42);transform:translateY(var(--ritual-bob,0px)) rotate(var(--ritual-tilt,0deg));transform-origin:50% 80%;transition:transform .24s cubic-bezier(.2,.75,.2,1)}
#ritual-scroll-cursor .ritual-direction{display:block;width:34px;text-align:center;color:#694a2d;font:600 14px/1 Arial,sans-serif;text-shadow:0 1px 2px #fff7e9;transform:translateY(var(--ritual-bob,0px));transition:transform .24s ease}
@media(prefers-reduced-motion:reduce),(pointer:coarse){#ritual-scroll-cursor{display:none!important}}
</style>"""
markup="""<div id="ritual-scroll-cursor" aria-hidden="true"><svg class="ritual-bottle" viewBox="0 0 42 66" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="ritualAmber15" x1="0" x2="1" y1="0" y2=".15"><stop stop-color="#422815"/><stop offset=".26" stop-color="#a5682c"/><stop offset=".55" stop-color="#78451c"/><stop offset="1" stop-color="#392316"/></linearGradient></defs><path d="M14 17h15v7H14z" fill="#332a20"/><rect x="12" y="11" width="19" height="7" rx="1" fill="#201f1b"/><path d="M19 11V6h-7V3h17q4 0 4 3v3h-4V7h-6v4z" fill="#211f1c"/><rect x="5" y="22" width="32" height="41" rx="6" fill="url(#ritualAmber15)" stroke="#3c2a1d" stroke-width=".7"/><path d="M9 29v27" stroke="#d5a36b" opacity=".5" stroke-width="1.2"/><rect x="7" y="32" width="28" height="22" rx=".4" fill="#eee6d3"/><text x="21" y="43" font-family="Georgia,serif" font-size="7" fill="#302820" text-anchor="middle">Aesoap</text><path d="M11 47h20M11 49h14" stroke="#8e806e" stroke-width=".5"/></svg><span class="ritual-direction">↓</span></div>"""
js="""<script id="scroll-ritual-behavior-v15">
(()=>{'use strict';
const c=document.getElementById('ritual-scroll-cursor'),arrow=c.querySelector('.ritual-direction'),story=document.getElementById('web-story');
const reduce=matchMedia('(prefers-reduced-motion: reduce)'),fine=matchMedia('(pointer:fine)');
let x=0,y=0,frame=0,timer=0,lastSign=0,observer=null;
function website(){return document.body.classList.contains('web-first')&&!document.body.classList.contains('vdeck-on')}
function enabled(){return website()&&fine.matches&&!reduce.matches}
function place(){frame=0;const px=x+52>innerWidth?x-49:x+17,py=Math.max(4,Math.min(innerHeight-72,y-18));c.style.transform='translate3d('+Math.round(px)+'px,'+Math.round(py)+'px,0)'}
function track(e){x=e.clientX;y=e.clientY;if(c.classList.contains('is-active')&&!frame)frame=requestAnimationFrame(place)}
function hide(){clearTimeout(timer);c.classList.remove('is-active');lastSign=0}
window.addEventListener('pointermove',track,{passive:true});
window.addEventListener('wheel',e=>{if(!enabled()||e.ctrlKey||Math.abs(e.deltaY)<1||Math.abs(e.deltaY)<Math.abs(e.deltaX))return;if(e.target.closest?.('video,input,select,textarea,[contenteditable=true]'))return;
x=e.clientX;y=e.clientY;const sign=e.deltaY>0?1:-1;if(sign!==lastSign){lastSign=sign;arrow.textContent=sign>0?'↓':'↑';c.style.setProperty('--ritual-bob',(sign*5)+'px');c.style.setProperty('--ritual-tilt',(sign*7)+'deg')}
place();c.classList.add('is-active');clearTimeout(timer);timer=setTimeout(hide,480)
},{passive:true});
document.documentElement.addEventListener('pointerleave',hide);window.addEventListener('blur',hide);document.addEventListener('visibilitychange',()=>{if(document.hidden)hide()});
function reveal(){if(!website()||reduce.matches||!('IntersectionObserver'in window)||!Element.prototype.animate)return;
if(observer)observer.disconnect();observer=new IntersectionObserver(entries=>{for(const e of entries){if(!e.isIntersecting)continue;observer.unobserve(e.target);if(e.target.dataset.ritualRevealed)return;e.target.dataset.ritualRevealed='true';if(reduce.matches||!website())continue;e.target.animate([{opacity:.66,translate:'0 18px'},{opacity:1,translate:'0 0'}],{duration:480,easing:'cubic-bezier(.22,.75,.25,1)',fill:'none'})}},{threshold:.12});
story.querySelectorAll('.opening-copy,.opening-images,.opening-chapters,.web-chapter .vd-copy,.web-chapter .vd-flag-art,.web-chapter .vd-market-layout,.web-chapter .vd-detail-art,.web-chapter .vd-film,.wl-section h2,.wl-section .wl-split,.wl-section .wl-grid,.wl-section .wl-compare,.web-closing-line').forEach(e=>{if(!e.dataset.ritualRevealed)observer.observe(e)})
}
let previous=website();new MutationObserver(()=>{const current=website();if(current!==previous){previous=current;hide();if(current)reveal();else observer?.disconnect()}}).observe(document.body,{attributes:true,attributeFilter:['class']});
reduce.addEventListener?.('change',()=>{hide();observer?.disconnect();if(!reduce.matches)reveal()});fine.addEventListener?.('change',hide);
reveal();
})();
</script>"""
s=s.replace('</body>',css+markup+js+'</body>',1).replace(' · Website Edition V14</title>',' · Scroll Edition V15</title>',1)
p.write_text(s)
print('Scroll ritual V15: non-blocking wheel cursor and progressive section reveals; film untouched')
