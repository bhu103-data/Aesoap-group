from pathlib import Path
import sys,re
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def patch(a,b):
 global s
 assert s.count(a)==1,(a[:160],s.count(a))
 s=s.replace(a,b,1)
# Reuse the accepted product scene renderer with its original live event handlers.
# Keep all source sections, templates, assets and speaker notes in the original document.
patch('<main>','<main id="web-story"><section id="site-opening" class="website-opening" aria-labelledby="opening-title"><div class="opening-copy"><p class="web-kicker">INDEPENDENT CLASSROOM PROPOSAL / 2026</p><h1 id="opening-title">The everyday.<br> <em>The shared story.</em></h1><p>Women’s Voices &amp; Social Media</p><p class="opening-intro">From the value of an everyday object to the power of women’s stories.</p><p class="opening-team">Beier Hu · Minji Jung · Minji Kim</p><div class="opening-links"><a href="#intro">Explore the story ↓</a><a href="#wl-1">Women’s Library →</a></div></div><div class="opening-images"><figure><img src="media/retailer-v7-5.jpg" alt="Aesop Resurrection Aromatique Hand Wash, original retailer photograph" fetchpriority="high"><figcaption>01 / OBJECT &amp; RITUAL</figcaption></figure><figure><img src="media/91a6dc0311bd20d8dfae.jpg" alt="Women’s Library campaign photograph from the original group presentation"><figcaption>02 / WOMEN’S VOICES</figcaption></figure></div></section>')
patch('<a class="brand" href="#intro">','<a class="brand" href="#site-opening">')
patch('<a data-part="1" href="#intro">Ritual</a><a data-part="1" href="#compare">Compare</a>','<a data-part="1" href="#intro">Product</a><a data-part="1" href="#compare">Compare</a><a data-part="1" href="#parody">Film</a>')
patch('<button id="present" type="button">Present ↗</button>','<button id="present" type="button">Present ↗</button><button id="web-present" type="button">Presentation mode ↗</button>')
patch('<p class="wl-names">Questions &amp; discussion</p><div class="wl-rule"></div>','<p class="wl-names">Questions &amp; discussion</p><div class="web-closing-line">An everyday ritual.<br><em>A shared cultural story.</em></div><div class="wl-rule"></div><div class="web-closing-links"><a href="#site-opening">Back to the beginning ↑</a><a href="#wl-7">Revisit our proposal →</a></div>')
# Exact group source content stays in the native HTML rather than being reduced to slide thumbnails.
patch('<p class="wl-bridge">These responses lead to our question: how can access and representation be improved?</p>','<p class="wl-bridge">These responses lead to our question: how can access and representation be improved?</p><p class="web-evidence-note">Instagram comment screenshots supplied in the original group presentation; original posts not independently reverified. <a href="https://www.instagram.com/aesopskincare/" target="_blank" rel="noopener noreferrer">Aesop on Instagram ↗</a></p>')
# Render all first-part scenes once for scrolling, moving nodes (not cloning controls).
old="try{render();root.classList.add('vd-ready');document.body.classList.add('vdeck-on');setInert(true)}catch(err)"
new="""function openDeck(){document.querySelectorAll('#web-story video').forEach(v=>v.pause());root.hidden=false;root.classList.add('vd-ready');document.body.classList.add('vdeck-on');$('vdReturn').hidden=true;setInert(true);render()}
function buildWebsite(){
 const saved=index, built=[];
 try{
  for(let i=0;i<7;i++){
   index=i;render();const d=slides[i],sec=$(d.src),chapter=el('div','web-chapter');chapter.dataset.tone=root.dataset.tone;
   const scene=el('div',main.className);Object.assign(scene.dataset,main.dataset);scene.classList.remove('vd-enter');while(main.firstChild)scene.append(main.firstChild);
   const h=scene.querySelector('h1');if(h){const h2=el('h2','web-scene-title',h.textContent);h.replaceWith(h2)}
   const go=scene.querySelector('.vd-flag-go');if(go)go.onclick=()=>document.getElementById('parody').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
   chapter.append(scene);
   const notes=sec.querySelector('details.notes');if(notes){const detail=notes.cloneNode(true);detail.open=false;detail.removeAttribute('id');detail.querySelectorAll('[id]').forEach(n=>n.removeAttribute('id'));chapter.append(detail)}
   built.push([sec,chapter])
  }
  built.forEach(([sec,chapter])=>{sec.append(chapter);sec.classList.add('web-migrated');const h=chapter.querySelector('.web-scene-title');if(h){h.id='web-heading-'+sec.id;sec.setAttribute('aria-labelledby',h.id)}});
 }catch(e){built.forEach(([sec,chapter])=>{chapter.remove();sec.classList.remove('web-migrated')});throw e}
 finally{index=saved;render()}
}
try{buildWebsite();root.classList.add('vd-ready');root.hidden=true;document.body.classList.remove('vdeck-on');setInert(false);$('vdReturn').hidden=true;$('web-present').onclick=openDeck;document.body.classList.add('web-first');document.querySelectorAll('#web-story .web-closing-links a').forEach(a=>a.addEventListener('click',()=>document.querySelectorAll('#web-story video').forEach(v=>v.pause())));if('IntersectionObserver'in window){const obs=new IntersectionObserver(entries=>entries.forEach(e=>{if(!e.isIntersecting)e.target.pause()}),{threshold:.08});document.querySelectorAll('#web-story .web-chapter video').forEach(v=>obs.observe(v))}}catch(err)"""
patch(old,new)
patch("$('vdReturn').hidden=false;$(slides[index].src).scrollIntoView","$('vdReturn').hidden=true;$(slides[index].src).scrollIntoView")
# Scope the established visual style to the seven migrated scenes; override the deck-only viewport.
styles=[]
for m in re.finditer(r'<style([^>]*)>(.*?)</style>',s,re.S):
 attr,css=m.groups()
 if any(x in attr for x in ['editorial-v4-design','real-photo-deck-fix','object-ritual-v5','editorial-v7','social-v7','brand-story-v8','product-story-v9','film-first-v10','film-polish-v11']):
  # Only duplicate deck-scoped selectors, not global body rules.
  import re as _r
  css=css.replace('body.vdeck-on{overflow:hidden!important}','')
  css=css.replace('#vdeck','.web-chapter').replace('h1','.web-scene-title')
  styles.append(css)
extra='''
body.web-first:not(.vdeck-on){background:#f5f1e8;color:#262820;overflow-y:auto!important;scroll-snap-type:none}
body.web-first:not(.vdeck-on) #web-story{scroll-snap-type:none}
body.web-first:not(.vdeck-on) header{background:#f5f1e8;color:#262820;border-bottom:1px solid #c8c0b2}
body.web-first:not(.vdeck-on) header a,body.web-first:not(.vdeck-on) header button{color:inherit}
body.web-first:not(.vdeck-on) #present,body.web-first:not(.vdeck-on) .slide-controls,body.web-first:not(.vdeck-on) #wlTiming{display:none!important}
#web-present{display:none}body.web-first:not(.vdeck-on) #web-present{display:block;border:1px solid #8c806e;background:transparent;color:#262820;padding:8px 12px;border-radius:0;font-size:12px}
#web-story .website-opening{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,6vw,110px);min-height:calc(100vh - var(--nav));padding:clamp(40px,7vw,110px);background:#24251f;color:#f4ecdb;align-items:center}
#web-story .opening-copy{text-align:left;max-width:720px}
#web-story .web-kicker{font:600 11px/1.4 Arial,sans-serif;letter-spacing:.18em;color:#c5a980}
#web-story .opening-copy h1{font:400 clamp(52px,7vw,128px)/.98 Georgia,serif;letter-spacing:-.06em;margin:25px 0 28px;color:inherit}
#web-story .opening-copy h1 em{font-weight:400;color:#d7bc94}
#web-story .opening-copy>p:not(.web-kicker){font-size:clamp(15px,1.5vw,24px);line-height:1.4;max-width:34ch}
#web-story .opening-intro{color:#d9d0bf}#web-story .opening-copy .opening-team{font-size:13px;color:#d9d0bf;margin-top:32px}
#web-story .opening-links,#web-story .web-closing-links{display:flex;gap:24px;flex-wrap:wrap;margin-top:30px}
#web-story .opening-links a,#web-story .web-closing-links a{border-bottom:1px solid #bd9e77;padding:7px 0;color:inherit;text-decoration:none;font-size:14px}
#web-story .opening-images{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:end;min-width:0}
#web-story .opening-images figure{margin:0;min-width:0}
#web-story .opening-images img{display:block;width:100%;height:clamp(220px,34vw,490px);object-fit:contain;background:#f8f6ee}
#web-story .opening-images figure:nth-child(2) img{object-fit:cover}
#web-story .opening-images figcaption{font:11px/1.5 Arial,sans-serif;letter-spacing:.12em;margin-top:12px;color:#d5c4aa}
body.web-first #web-story .web-migrated{padding:0!important;display:block!important;overflow:visible!important;min-height:0!important;background:#f5f1e8}
body.web-first #web-story .web-migrated>.inner{display:none!important}
#web-story .web-chapter{position:relative;inset:auto;z-index:auto;display:flex;flex-direction:column;width:100%;height:auto;overflow:visible;min-height:0;max-height:none;background:var(--vd-paper);color:var(--vd-ink);border-bottom:1px solid var(--vd-rule)}
#web-story .web-chapter .vd-main{flex:none;min-height:clamp(580px,calc(100vh - var(--nav) - 30px),940px);height:auto;max-height:none;overflow:visible;padding:clamp(32px,5vw,92px);animation:none!important;align-content:center}
#web-story .web-chapter .vd-main.flagship{padding:0;min-height:clamp(620px,calc(100vh - var(--nav)),920px)}
#web-story .web-chapter .flagship .vd-flag-art{height:clamp(580px,70vh,810px)}
#web-story .web-chapter .vd-main .web-scene-title{margin:12px 0 18px;max-width:22ch}
#web-story .web-chapter .vd-main.flagship .web-scene-title{max-width:12ch}
#web-story .web-chapter .vd-main.hero>.vd-art{height:auto;max-height:580px;min-height:0;align-self:center}
#web-story .web-chapter .vd-main.product-detail .vd-detail-art{height:clamp(420px,60vh,690px)}
#web-story .web-chapter .vd-main.compare .vd-products{min-height:360px}
#web-story .web-chapter .vd-main.compare .vd-retail-photo{flex:none;height:clamp(180px,23vw,310px)}
#web-story .web-chapter .vd-main.film .vd-film{grid-template-rows:auto auto auto;width:100%;max-width:1080px;align-self:center}
#web-story .web-chapter .vd-main.film video{width:100%;height:auto;aspect-ratio:16/9;max-height:70vh}
#web-story .web-chapter>.notes{margin:0 auto 26px;width:min(88%,1200px);color:var(--vd-ink);background:transparent;border:0;border-top:1px solid var(--vd-rule)}
#web-story .web-chapter>.notes summary{font-size:13px;color:var(--vd-muted)}
#web-story .wl-section{padding:clamp(45px,6.5vw,100px)!important;min-height:0!important;scroll-margin-top:var(--nav);border-bottom:1px solid #c8c0b2}
#web-story .wl-section .wl-inner{gap:clamp(20px,3vw,44px);max-width:1320px;text-align:left;align-items:stretch}
#web-story .wl-section h2{font:400 clamp(38px,5.3vw,84px)/1.02 Georgia,serif;letter-spacing:-.045em;max-width:20ch;margin:0}
#web-story .wl-section .wl-card{border:0;border-top:1px solid currentColor;background:none;box-shadow:none;border-radius:0;padding:20px 0}
#web-story .wl-section .wl-art{object-fit:contain;max-height:520px}
#web-story .wl-section .wl-grid.three .wl-art{height:clamp(160px,20vw,300px);width:100%;object-fit:contain}
#web-story .wl-section .wl-list li{font-size:clamp(15px,1.25vw,21px);line-height:1.45;margin-bottom:10px}
#web-story .wl-section .wl-top{font-size:11px;letter-spacing:.13em}
#web-story .wl-section .wl-tools{justify-content:flex-start;opacity:.85}
#web-story .wl-section .wl-bridge,#web-story .wl-section .wl-summary{max-width:72ch;line-height:1.5}
#web-story .wl-section .wl-compare{width:100%;gap:0;background:none;box-shadow:none}
#web-story .wl-section .wl-compare>div{border-bottom:1px solid #bbb4a7;padding:20px 16px;background:transparent}
#web-story .wl-section .web-evidence-note{font-size:12px;color:#615b4e;line-height:1.5}
#web-story #wl-1,#web-story #wl-11{min-height:70vh!important}
#web-story .web-closing-line{font:400 clamp(42px,6vw,100px)/1.05 Georgia,serif;letter-spacing:-.045em;margin:12px 0;color:inherit}
#web-story .web-closing-line em{font-weight:400;color:#d7bc94}
#web-story .web-closing-links{margin-top:0}
body.web-first #web-story [data-appendix=true]{display:none!important}
body.web-first.web-appendix #web-story [data-appendix=true]{display:grid!important}
@media(max-width:850px){#web-story .website-opening{grid-template-columns:1fr;gap:25px;padding:40px 24px}#web-story .opening-images img{height:240px}#web-story .web-chapter .vd-main.hero,#web-story .web-chapter .vd-main.product-detail,#web-story .web-chapter .vd-main.flagship{grid-template-columns:1fr;grid-template-rows:auto auto}#web-story .web-chapter .vd-main{padding:28px 20px;min-height:0}#web-story .web-chapter .vd-main.flagship .vd-copy{padding:32px 20px}#web-story .web-chapter .flagship .vd-flag-art{height:430px}#web-story .web-chapter .vd-main.compare .vd-products{grid-template-columns:repeat(2,minmax(0,1fr))}#web-story .web-chapter .vd-market-copy{grid-template-columns:1fr 1fr}#web-story .web-chapter .vd-voices{grid-template-columns:1fr}#web-story .wl-section{padding:38px 24px!important}#web-story .wl-section .wl-grid,#web-story .wl-section .wl-split{grid-template-columns:1fr}#web-story .wl-section .wl-compare{grid-template-columns:1fr 1fr}#web-story .wl-section .wl-compare>div{padding:12px 6px;font-size:14px}}
@media(prefers-reduced-motion:reduce){#web-story *{animation:none!important;scroll-behavior:auto!important}}
'''
# Reveal existing appendix when an explicit appendix link is used.
appendix="""<script id="website-appendix-v12">(()=>{function reveal(hash){if(['#validation','#budget','#economics','#roadmap','#decision','#portfolio','#portfolio-lab'].includes(hash))document.body.classList.add('web-appendix')}document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a)reveal(a.getAttribute('href'))},true);window.addEventListener('hashchange',()=>reveal(location.hash));reveal(location.hash)})();</script>"""
patch('</body>','<style id="website-first-v12">'+'\n'.join(styles)+extra+'</style>'+appendix+'</body>')
patch(' · Film Edition V11</title>',' · Website Edition V12</title>')
p.write_text(s)
print('V12: scroll-first website, opening and closing, complete native group source, optional projection mode')
