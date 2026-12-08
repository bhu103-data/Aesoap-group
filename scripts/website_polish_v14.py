from pathlib import Path
import sys,re,json
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
def patch(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
patch('<a data-part="1" href="#compare">Compare</a><a data-part="1" href="#parody">Film</a>','<a data-part="1" href="#compare">Compare</a><a data-part="1" href="#retail">Story</a><a data-part="1" href="#parody">Film</a>')
patch('<button id="web-present" type="button">Presentation mode ↗</button></header>','<div class="web-header-actions"><button id="web-fullscreen" type="button" aria-label="Enter website full screen">Full screen</button><button id="web-present" type="button">Slide view ↗</button></div><div class="web-reading-progress" aria-hidden="true"><i></i></div></header>')
patch('<p class="opening-intro">From the value of an everyday object to the power of women’s stories.</p>','<p class="opening-intro">From the value of an everyday object to the power of women’s stories.</p>')
patch('<a href="#intro">Explore the story ↓</a><a href="#wl-1">Women’s Library →</a>','<a href="#intro">Explore the story ↓</a><a href="#parody">Watch the film · 48s →</a>')
patch('</div></section><div id="startupNotice">','''</div><nav class="opening-chapters" aria-label="Three parts of the proposal"><a href="#intro"><small>01 / PRODUCT &amp; RITUAL</small><span>Beier Hu</span></a><a href="#wl-1"><small>02 / WOMEN’S LIBRARY</small><span>Minji Jung</span></a><a href="#wl-7"><small>03 / OUR CAMPAIGN</small><span>Minji Kim</span></a></nav></section><div id="startupNotice">''')
patch('<div class="web-closing-links"><a href="#site-opening">Back to the beginning ↑</a><a href="#wl-7">Revisit our proposal →</a></div>','''<div class="web-closing-links"><a href="#site-opening">Back to the beginning ↑</a><a href="#wl-7">Revisit our proposal →</a><a href="#parody">Watch the film again →</a></div>''')
patch(' · Website Edition V13</title>',' · Website Edition V14</title>')
css=r'''
body.web-first:not(.vdeck-on) #startupNotice{display:none!important}
body.web-first:not(.vdeck-on) header{height:auto;min-height:var(--nav);padding:10px clamp(20px,4vw,72px);gap:clamp(12px,2vw,30px);background:rgba(245,241,232,.97)}
body.web-first:not(.vdeck-on) header .brand{flex:none}
body.web-first:not(.vdeck-on) header nav{gap:clamp(10px,1.5vw,25px);flex:1;justify-content:center;min-width:0}
body.web-first:not(.vdeck-on) header nav a{font-size:clamp(11px,.98vw,15px);white-space:nowrap;text-decoration:none;border-bottom:1px solid transparent;padding:8px 0;color:#56584e}
body.web-first:not(.vdeck-on) header nav a[aria-current=location]{color:#282922;border-color:#96704b}
.web-header-actions{display:none}
body.web-first:not(.vdeck-on) .web-header-actions{display:flex;align-items:center;gap:8px;flex:none}
body.web-first:not(.vdeck-on) .web-header-actions button{font:12px/1.15 Arial,sans-serif;white-space:nowrap;border-radius:0;background:transparent;color:#262820;border:1px solid #a89b86;padding:8px 10px}
.web-reading-progress{display:none}
body.web-first:not(.vdeck-on) .web-reading-progress{display:block;position:absolute;bottom:0;left:0;width:100%;height:2px;pointer-events:none}
.web-reading-progress i{display:block;background:#9e744b;height:100%;width:0;transition:none}
#web-story .website-opening{grid-template-rows:minmax(0,1fr) auto;gap:clamp(18px,3vw,44px) clamp(28px,5vw,85px);padding:clamp(38px,5vw,88px) clamp(30px,6vw,100px) 30px}
#web-story .opening-images{grid-template-columns:1.12fr .88fr;gap:12px}
#web-story .opening-images figure:nth-child(2) img{object-fit:contain;background:#d9cdb7}
#web-story .opening-images figure:nth-child(2){align-self:end}
#web-story .opening-images img{height:clamp(230px,29vw,470px)}
#web-story .opening-chapters{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,3vw,48px);border-top:1px solid #7e7565;padding-top:18px}
#web-story .opening-chapters a{display:flex;flex-direction:column;gap:5px;text-decoration:none;color:#eee3ce;align-items:flex-start}
#web-story .opening-chapters a small{font:600 10px/1.4 Arial,sans-serif;color:#c9ad87;letter-spacing:.13em}
#web-story .opening-chapters a span{font:400 clamp(16px,1.6vw,26px)/1.2 Georgia,serif}
#web-story .opening-chapters a:hover span{text-decoration:underline;text-underline-offset:5px}
body.web-first #web-story>section{scroll-margin-top:var(--web-nav-height,var(--nav))}
#web-story .web-chapter>.notes{border-radius:0;padding:10px 0}
#web-story .wl-section .wl-tools button{border-radius:0;box-shadow:none}
#web-story .wl-section .wl-art{max-width:100%;height:auto;object-fit:contain}
#web-story #wl-4 .wl-card img{height:clamp(165px,21vw,310px);object-fit:contain}
#web-story #wl-5 .wl-card img{height:clamp(170px,23vw,340px);object-fit:contain}
#web-story #wl-11 .web-closing-line{max-width:17ch}
#web-story .web-closing-links a{font-size:clamp(13px,1vw,16px)}
@media(max-width:1050px){body.web-first:not(.vdeck-on) header{flex-wrap:wrap;gap:8px 16px}body.web-first:not(.vdeck-on) header nav{order:3;flex-basis:100%;justify-content:flex-start;overflow-x:auto;scrollbar-width:thin}body.web-first:not(.vdeck-on) .web-header-actions{margin-left:auto}}
@media(max-width:850px){#web-story .website-opening{grid-template-columns:1fr;grid-template-rows:auto;gap:24px;padding:36px 24px 25px}#web-story .opening-images img{height:245px}#web-story .opening-chapters{grid-template-columns:1fr;gap:12px}#web-story .opening-chapters a{border-bottom:1px solid #7e7565;padding-bottom:10px}body.web-first:not(.vdeck-on) header{padding:8px 12px}}
'''
js=r'''<script id="website-polish-nav-v14">(()=>{const $=id=>document.getElementById(id),header=document.querySelector('body > header'),btn=$('web-fullscreen'),progress=document.querySelector('.web-reading-progress i'),links=[...header.querySelectorAll('nav a[href^="#"]')],groups={'site-opening':null,intro:'#intro',compare:'#compare',retail:'#retail',parody:'#parody',value:'#parody',reviews:'#parody',audience:'#parody','wl-1':'#wl-1','wl-2':'#wl-1','wl-3':'#wl-1','wl-4':'#wl-1','wl-5':'#wl-1','wl-6':'#wl-6','wl-7':'#wl-6','wl-8':'#wl-6','wl-9':'#wl-6','wl-10':'#wl-6','wl-11':'#wl-6'};let pending=false;
function update(){pending=false;if(!document.body.classList.contains('web-first')||document.body.classList.contains('vdeck-on'))return;const h=header.getBoundingClientRect().height;document.documentElement.style.setProperty('--web-nav-height',h+'px');const sections=[...document.querySelectorAll('#web-story > section')].filter(x=>x.getClientRects().length);const y=h+Math.min(140,innerHeight*.18);let current=sections[0];for(const sec of sections){if(sec.getBoundingClientRect().top<=y)current=sec;else break}const active=current?.dataset.appendix==='true'?'#validation':groups[current?.id];links.forEach(a=>{if(a.getAttribute('href')===active)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});const end=$('wl-11').getBoundingClientRect().bottom+scrollY;progress.style.width=Math.min(100,Math.max(0,scrollY/Math.max(1,end-innerHeight)*100))+'%'}
function queue(){if(!pending){pending=true;requestAnimationFrame(update)}}
window.addEventListener('scroll',queue,{passive:true});window.addEventListener('resize',queue,{passive:true});window.addEventListener('hashchange',queue);if('ResizeObserver'in window)new ResizeObserver(queue).observe(header);new MutationObserver(queue).observe(document.body,{attributes:true,attributeFilter:['class']});btn.addEventListener('click',async()=>{try{if(document.fullscreenElement){await document.exitFullscreen()}else if(document.documentElement.requestFullscreen){await document.documentElement.requestFullscreen()}else if(document.documentElement.webkitRequestFullscreen){document.documentElement.webkitRequestFullscreen()}else{btn.textContent='Browser full screen unavailable'}}catch(e){btn.textContent='Browser full screen unavailable'}});document.addEventListener('fullscreenchange',()=>{btn.textContent=document.fullscreenElement?'Exit full screen':'Full screen';btn.setAttribute('aria-label',document.fullscreenElement?'Exit website full screen':'Enter website full screen');queue()});queue()})();</script>'''
patch('</body>','<style id="website-polish-v14">'+css+'</style>'+js+'</body>')
p.write_text(s)
print('V14: clean website opening, three-part navigation, reading progress and website fullscreen; film and group source unchanged')
