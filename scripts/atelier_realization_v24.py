from pathlib import Path
import sys,base64,json,hashlib
p=Path(sys.argv[1])/'index.html';s=p.read_text();media=p.parent/'media'
assert 'sensory-voyage-v23' in s and s.count('media/price-paradox-v20.mp4')==3
assets=json.loads(Path(__file__).with_name('v24_scene_assets.json').read_text())
hashes={'atelier':'acc8c3855075c475649ca7f2daebaf69b57b761643dc4ad1171be898f3db38dd','handwash':'62ec2f8f12f2bbbace6ccb5bab63647902aaecf107e80a6b85fd2dadbe7f2e89','library':'1900065ebea2ae85eca3ad3864a9245ccf5204960c0efa27d0df86af88d716d8','read':'b1519ad8c1eaff3c1a5d49c230a7fd057c68a3719ea0998b16ad5534bd46a309','care':'f4c6ce935b0e49d82f6340a2423ab90f6d31de30df524618bf04d2d5abca7017','share':'101e01a37de2729a068fc154a2533fa01fc12914c861190401af13aeb890155d','closing':'f3c5fe6cdf485026ab0b3afc11a8181001c3225f4c23466df9fb8b64556c70a6'}
for name,sha in hashes.items():
 data=base64.b64decode(assets[name],validate=True);assert hashlib.sha256(data).hexdigest()==sha,name
 (media/f'v24-{name}.jpg').write_bytes(data)
css="""<style id="atelier-realization-v24">
body.atelier-realized{--a-paper:#e5d6bf;--a-dark:#251e17;--a-ink:#29221a;--a-cream:#f5e9d4}
body.atelier-realized.web-first:not(.vdeck-on) header{background:#28231b;color:var(--a-cream);border-bottom:1px solid #5b4d3d;min-height:62px;padding:10px clamp(24px,6vw,110px)}
body.atelier-realized.web-first:not(.vdeck-on) header .brand{font:400 32px/1 Georgia,serif;letter-spacing:-.04em;color:var(--a-cream)}
body.atelier-realized.web-first:not(.vdeck-on) header nav a{color:#e4d4b9;font:11px/1.4 Arial,sans-serif;text-transform:uppercase;letter-spacing:.15em}
body.atelier-realized.web-first:not(.vdeck-on) header nav a[aria-current=location]{color:#fff3dd;border-color:#d2b58a}
#web-story .atelier-scene{position:relative!important;isolation:isolate;overflow:hidden;display:grid!important;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)!important;grid-template-rows:auto!important;align-items:center;min-height:clamp(470px,calc(100vh - 62px),950px)!important;max-width:none!important;width:100%!important;padding:0!important;gap:0!important;margin:0!important}
#web-story .atelier-scene .atelier-visual{position:relative;grid-column:2;grid-row:1;align-self:stretch;min-height:0;height:100%;width:100%;overflow:hidden;margin:0;z-index:0;background:transparent}
#web-story .atelier-scene .atelier-visual img{display:block;width:100%;height:100%;position:absolute;inset:0;object-fit:cover;object-position:50% 50%;border:0;background:none}
#web-story .atelier-scene .atelier-visual:after{content:'';position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,var(--atelier-shadow,#261e17) 0%,transparent 25%)}
#web-story .atelier-scene .atelier-copy{grid-column:1;grid-row:1;position:relative;z-index:2;padding:clamp(35px,6vw,110px);min-width:0;align-self:center;max-width:none}
#web-story .atelier-copy .atelier-kicker{font:11px/1.6 Arial,sans-serif;letter-spacing:.22em;text-transform:uppercase;margin:0 0 22px;color:inherit}
#web-story .atelier-copy .atelier-title{font:400 clamp(48px,6.1vw,108px)/1.01 Georgia,'Times New Roman',serif;letter-spacing:-.045em;margin:0 0 26px;color:inherit;max-width:13ch}
#web-story .atelier-copy .atelier-words{font:12px/1.8 Arial,sans-serif;letter-spacing:.19em;text-transform:uppercase;color:inherit;margin:0 0 22px}
#web-story .atelier-copy .atelier-rule{width:50px;height:1px;background:currentColor;opacity:.65;margin-top:25px}
#web-story .atelier-copy .atelier-credit{font:11px/1.4 Arial,sans-serif;letter-spacing:.025em;opacity:.8;margin:24px 0 0}
#web-story .atelier-copy .atelier-link{display:inline-block;margin:24px 0 0;padding:9px 0;color:inherit;text-decoration:none;border-bottom:1px solid currentColor;font:13px/1.4 Arial,sans-serif;letter-spacing:.04em}
#web-story .atelier-copy .atelier-link:hover{opacity:.72}
#web-story .atelier-hero{--atelier-shadow:#2b2119;background:#2b2119;color:#f5e9d4}
#web-story .atelier-hero:before,#web-story .atelier-closing:before{content:'';position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse at 22% 12%,#86704d55,transparent 48%),linear-gradient(110deg,#35291d,#221b15);pointer-events:none}
#web-story .atelier-hero .atelier-title{max-width:15ch}
#web-story .atelier-hero .atelier-visual img{object-position:50% 55%}
#web-story .atelier-product{--atelier-shadow:#d8c3a6;background:#d8c3a6;color:#231c16}
#web-story .atelier-product .atelier-visual img{object-fit:contain;object-position:center bottom;background:#d8c3a6}
#web-story .atelier-product .atelier-visual:after{background:linear-gradient(90deg,#d8c3a6 0%,transparent 20%)}
#web-story .atelier-library{--atelier-shadow:#28241c;background:#28241c;color:#f5e9d4}
#web-story #wl-1.atelier-library-host{padding:0!important;min-height:0!important}
#web-story #wl-1.atelier-library-host>.wl-inner{max-width:none!important;width:100%!important;margin:0!important;padding:0!important}
#web-story #wl-1 .atelier-library .atelier-visual img{object-position:58% 50%}
#web-story .atelier-library .atelier-title{max-width:10ch}
#web-story .atelier-campaign{background:#e5d6bf;color:#29221a;display:block!important;padding:clamp(34px,5.5vw,95px)!important;width:100%;min-height:0!important}
#web-story #wl-7.atelier-campaign-host{padding:0!important;background:#e5d6bf;color:#29221a;min-height:0!important}
#web-story #wl-7.atelier-campaign-host>.wl-inner{max-width:none;width:100%;padding:0;margin:0}
#web-story .atelier-campaign-head{display:flex;justify-content:space-between;align-items:end;gap:28px;margin-bottom:32px}
#web-story .atelier-campaign-head .atelier-title{font:400 clamp(38px,4.8vw,80px)/1.03 Georgia,serif;letter-spacing:-.045em;margin:10px 0 0;max-width:22ch}
#web-story .atelier-campaign-head .atelier-kicker,#web-story .atelier-campaign-head .atelier-words{font:11px/1.8 Arial,sans-serif;letter-spacing:.18em;text-transform:uppercase;margin:0}
#web-story .atelier-tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,2vw,30px)}
#web-story .atelier-tiles figure{margin:0;min-width:0}
#web-story .atelier-tiles img{display:block;width:100%;aspect-ratio:1.1;object-fit:cover;object-position:center;transition:filter .45s ease,transform .6s ease}
#web-story .atelier-tile-image{display:block;overflow:hidden}
#web-story .atelier-tiles a:hover img{transform:scale(1.035)}
#web-story .atelier-tiles figcaption{font:11px/1.6 Arial,sans-serif;letter-spacing:.17em;text-transform:uppercase;padding:16px 0;text-align:center}
#web-story .atelier-campaign .atelier-credit{font:11px/1.4 Arial,sans-serif;opacity:.8;margin:14px 0 0}
#web-story .web-chapter .vd-main.film{background:#3b3a2b;color:#f5e9d4;display:grid!important;grid-template-columns:minmax(0,.65fr) minmax(0,1.35fr)!important;grid-template-rows:auto!important;align-items:center;gap:clamp(18px,4vw,70px);padding:clamp(34px,5vw,80px)!important}
#web-story .web-chapter .vd-main.film>.vd-copy{display:flex!important;flex-direction:column;align-items:start;gap:10px}
#web-story .web-chapter .vd-main.film .web-scene-title{font:400 clamp(32px,3.5vw,64px)/1.05 Georgia,serif;max-width:15ch}
#web-story .web-chapter .vd-main.film .vd-film{min-width:0}
#web-story .web-chapter .vd-main.film video{width:100%!important;height:auto!important;max-height:none!important;aspect-ratio:16/9;object-fit:contain;display:block}
#web-story .web-chapter .vd-main.film .final-film-caption{width:100%}
#web-story #wl-11.atelier-closing-host{padding:0!important;min-height:0!important}
#web-story #wl-11.atelier-closing-host>.wl-inner{max-width:none;width:100%;padding:0;margin:0}
#web-story .atelier-closing{--atelier-shadow:#382b1f;background:#382b1f;color:#f5e9d4;min-height:clamp(350px,57vh,680px)!important}
#web-story .atelier-closing .atelier-title{font-size:clamp(48px,6vw,100px)}
#web-story .atelier-closing .atelier-visual img{object-position:50% 65%}
#web-story .atelier-scene.atelier-enter .atelier-copy{animation:atelier-copy-in .95s cubic-bezier(.2,.65,.3,1) both}
@keyframes atelier-copy-in{from{transform:translateY(16px);opacity:.35}to{transform:none;opacity:1}}
@media(max-width:850px){#web-story .atelier-scene{grid-template-columns:1fr!important;grid-template-rows:auto minmax(280px,55vh)!important;min-height:0!important}#web-story .atelier-scene .atelier-copy{grid-column:1;grid-row:1;padding:36px 24px}#web-story .atelier-scene .atelier-visual{grid-column:1;grid-row:2}#web-story .atelier-scene .atelier-visual:after{background:linear-gradient(180deg,var(--atelier-shadow) 0%,transparent 22%)}#web-story .atelier-campaign-head{display:block}#web-story .atelier-campaign-head .atelier-words{margin-top:12px}#web-story .web-chapter .vd-main.film{grid-template-columns:1fr!important}#web-story .atelier-tiles{gap:10px}#web-story .atelier-tiles figcaption{font-size:10px;letter-spacing:.08em}}
@media(prefers-reduced-motion:reduce){#web-story .atelier-scene.atelier-enter .atelier-copy{animation:none}#web-story .atelier-tiles img{transition:none}}

/* V24.1: classroom contrast, editorial display and group conclusion */
#web-story #intro .atelier-product{--atelier-shadow:#303429;background:#303429;color:#fff3dd}
#web-story #intro .atelier-product .atelier-copy{color:#fff3dd!important}
#web-story #intro .atelier-product .atelier-title,#web-story #intro .atelier-product .atelier-kicker,#web-story #intro .atelier-product .atelier-words,#web-story #intro .atelier-product .atelier-link,#web-story #intro .atelier-product .atelier-credit{color:#fff3dd!important;opacity:1!important}
#web-story #intro .atelier-product .atelier-visual img{background:#d8c3a6}
#web-story #intro .atelier-product .atelier-visual:after{background:linear-gradient(90deg,#303429 0%,transparent 19%)}
#web-story .atelier-hero .atelier-title{font-size:clamp(54px,6.7vw,118px);max-width:12ch}
#web-story .atelier-hero .atelier-words{max-width:44ch;font:400 clamp(16px,1.35vw,23px)/1.55 Georgia,serif;letter-spacing:0;text-transform:none}
#web-story .atelier-scene .atelier-link{padding:12px 0;min-height:44px;transition:opacity .2s ease}
#web-story .atelier-scene .atelier-link:focus-visible{outline:2px solid currentColor;outline-offset:5px}
#web-story #compare .vd-main.compare{background:#e9dfce;color:#27291f}
#web-story #compare .vd-products{gap:clamp(12px,1.6vw,28px)}
#web-story #compare .vd-product{border:0!important;border-bottom:2px solid #afa086!important;background:#e5d9c4;box-shadow:0 12px 20px #3c30200e;padding:0 10px 16px;transition:transform .3s ease}
#web-story #compare .vd-product:hover{transform:translateY(-5px)}
#web-story #compare .vd-product .vd-retail-photo{background:#fff;border:0;margin:0 -10px 8px;width:calc(100% + 20px)}
#web-story #compare .vd-product .vd-retail-photo img{mix-blend-mode:normal!important;object-fit:contain!important}
#web-story #compare .vd-product.vd-aesop-focus{background:#34382a;color:#fff3dd;border-bottom-color:#ad946b!important}
#web-story #compare .vd-aesop-focus :is(small,b,.vd-variant,.vd-focus-tag){color:#fff3dd!important}
#web-story #compare .vd-market-focus{border-top:1px solid #a79a82;padding-top:12px}
#web-story .v9-value-signals>div{padding:15px 0;border-top:1px solid #a29177}
#web-story .v9-value-signals strong{font-size:clamp(18px,1.6vw,28px)}
#web-story #wl-11 .atelier-closing{--atelier-shadow:#24281e;background:#24281e;color:#fff3dd;min-height:calc(100vh - 64px)!important}
#web-story #wl-11 .atelier-closing .atelier-copy{padding:clamp(28px,5vw,88px)}
#web-story #wl-11 .atelier-closing .atelier-title{font-size:clamp(42px,4.7vw,86px);line-height:1.02;max-width:14ch}
#web-story #wl-11 .atelier-closing .atelier-words{font:400 clamp(15px,1.1vw,20px)/1.5 Georgia,serif;letter-spacing:0;text-transform:none;max-width:45ch;margin-bottom:12px}
#web-story .proposal-conclusion-summary{font:400 clamp(15px,1.12vw,21px)/1.5 Georgia,serif;max-width:48ch;margin:0 0 24px;color:#fff3dd}
#web-story .proposal-conclusion-points{display:grid;grid-template-columns:1fr 1fr;gap:13px 20px;margin:0 0 18px;padding:0;list-style:none}
#web-story .proposal-conclusion-points li{font:400 clamp(15px,1.2vw,22px)/1.3 Georgia,serif;border-bottom:1px solid #c8ae82;padding:0 0 10px;color:#fff3dd}
#web-story #wl-11 .atelier-closing .atelier-credit{color:#f3e4ca;opacity:1}
@media(max-width:850px){#web-story #intro .atelier-product .atelier-visual:after{background:linear-gradient(180deg,#303429,transparent 20%)}#web-story #wl-11 .atelier-closing{min-height:0!important}#web-story #compare .vd-product:hover{transform:none}}
@media(prefers-reduced-motion:reduce){#web-story #compare .vd-product,#web-story .atelier-scene .atelier-link{transition:none!important}}

</style>"""
js="""<script id="atelier-realization-behavior-v24">
(()=>{'use strict';
function init(){
 if(!document.body.classList.contains('sensory-voyage'))return false;
 const $=id=>document.getElementById(id),make=(tag,cl,t)=>{const e=document.createElement(tag);if(cl)e.className=cl;if(t)e.textContent=t;return e};
 function photo(name,alt,eager=false){const figure=make('figure','atelier-visual'),im=make('img');im.src='media/v24-'+name+'.jpg';im.alt=alt;im.decoding='async';im.loading=eager?'eager':'lazy';if(eager)im.fetchPriority='high';figure.append(im);return figure}
 function scene(kind,id,name,alt,kicker,title,words,credit,link,eager=false){
 const host=make('div','atelier-scene atelier-'+kind),copy=make('div','atelier-copy');
 const heading=make(id==='site-opening'?'h1':'h2','atelier-title',title);heading.id='atelier-heading-'+id;
 copy.append(make('p','atelier-kicker',kicker),heading,make('p','atelier-words',words),make('div','atelier-rule'));
 if(link){const a=make('a','atelier-link',link[1]);a.href=link[0];copy.append(a)}
 copy.append(make('p','atelier-credit',credit));host.append(copy,photo(name,alt,eager));return host
 }
 function replace(host,scene,sec){const old=[...host.children];const archive=make('div','atelier-preserved');archive.hidden=true;archive.inert=true;old.forEach(e=>archive.append(e));host.append(scene,archive);sec.setAttribute('aria-labelledby',scene.querySelector('h1,h2').id)}
 const opening=$('site-opening');opening.classList.remove('voyage-opening','website-opening');opening.classList.add('atelier-opening-host');opening.style.cssText='display:block;padding:0;min-height:0';
 replace(opening,scene('hero','site-opening','atelier','Concept interior with warm shelves, amber bottles and a stone counter','Object & ritual','The art of everyday ritual.','From a familiar object to a platform for women’s voices.','Independent classroom concept · Beier Hu · Minji Jung · Minji Kim',['#intro','Explore the ritual ↓'],true),opening);
 const intro=$('intro'),chapter=intro.querySelector('.web-chapter'),old=chapter.querySelector('.vd-main');old.hidden=true;old.inert=true;
 const product=scene('product','intro','handwash','Concept amber hand wash bottle on stone with natural leaves','The product','Hand Wash','Cleanse / Care / Discover','Concept product image · Actual retailer comparison follows.',['#compare','Explore the comparison →']);chapter.prepend(product);intro.setAttribute('aria-labelledby',product.querySelector('h2').id);
 const lib=$('wl-1');lib.classList.add('atelier-library-host');replace(lib.querySelector('.wl-inner'),scene('library','wl-1','library','Concept reading room with timber bookshelves, books and a glowing lamp','The library','The Women’s Library.','Reading / Dialogue / Culture','Concept reading space · Original campaign images follow.',['#wl-3','Explore the library →']),lib);
 const campaign=$('wl-7');campaign.classList.add('atelier-campaign-host');const c=make('div','atelier-campaign'),head=make('div','atelier-campaign-head'),copy=make('div');const h=make('h2','atelier-title','Voices in Every Neighborhood.');h.id='atelier-heading-wl-7';copy.append(make('p','atelier-kicker','The campaign'),h);head.append(copy,make('p','atelier-words','People / Place / Story'));const tiles=make('div','atelier-tiles');
 [['read','Books in warm sunlight','READ · Free reading list','#wl-8'],['care','Hands holding a concept amber bottle','WATCH · Local writers','#wl-8'],['share','Leaves and shadows on stone','JOIN · Events & feedback','#wl-9']].forEach(([name,alt,label,href])=>{const f=make('figure'),a=make('a','atelier-tile-image');a.href=href;a.setAttribute('aria-label',label);const im=make('img');im.src='media/v24-'+name+'.jpg';im.alt=alt;im.loading='lazy';im.decoding='async';a.append(im);f.append(a,make('figcaption','',label));tiles.append(f)});
 c.append(head,tiles,make('p','atelier-credit','Proposed campaign · Concept illustrations, not documentary photographs'));replace(campaign.querySelector('.wl-inner'),c,campaign);
 const closing=$('wl-11');closing.classList.add('atelier-closing-host');replace(closing.querySelector('.wl-inner'),scene('closing','wl-11','closing','Concept ceramic vase, books and warm stone wall','11 / The proposal','Her Stories, Closer to Home','Aesop’s Women’s Library uses books, digital storytelling, and audience participation to highlight women’s voices.','Thank you · Beier Hu / Minji Jung / Minji Kim · Independent classroom proposal.',['#site-opening','Back to the beginning ↑']),closing);
 const closingCopy=closing.querySelector('.atelier-closing .atelier-copy');
 const summary=make('p','proposal-conclusion-summary','Our proposal builds on this approach by making local writers and online participation more accessible.');
 const points=make('ul','proposal-conclusion-points');
 ['Local writers','Online reading lists','Neighborhood events','Accessibility'].forEach(t=>points.append(make('li','',t)));
 closingCopy.querySelector('.atelier-words').after(summary,points);
 const nav=document.querySelector('body > header');nav.querySelector('.brand').textContent='Aesoap';const labels={'#intro':'Ritual','#compare':'Compare','#retail':'Story','#parody':'Film','#wl-1':'Library','#wl-7':'Campaign'};for(const a of nav.querySelectorAll('nav a')){if(labels[a.getAttribute('href')])a.textContent=labels[a.getAttribute('href')]}
 document.body.classList.add('atelier-realized');
 if('IntersectionObserver'in window){const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('atelier-enter');observer.unobserve(e.target)}}),{threshold:.18});document.querySelectorAll('.atelier-scene').forEach(e=>observer.observe(e))}
 return true
}
if(!init()){const ob=new MutationObserver(()=>{if(init())ob.disconnect()});ob.observe(document.body,{attributes:true,attributeFilter:['class']})}
})();</script>"""
s=s.replace('</body>',css+js+'</body>',1)
p.write_text(s)
print('V24: seven exact concept image crops, real responsive layout, original data/film retained, no presentation interface')
