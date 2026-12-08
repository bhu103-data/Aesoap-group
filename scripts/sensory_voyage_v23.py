from pathlib import Path
import sys,re
p=Path(sys.argv[1])/'index.html';s=p.read_text()
assert 'library-editorial-v22' in s and s.count('media/price-paradox-v20.mp4')==3
# Editorial treatment inspired by the immersive journey of the Studio Regale
# candle launch; no borrowed assets, markup, soundtrack, or illustration.
s=re.sub(r'<title>.*?</title>','<title>Aesoap — Object &amp; Ritual</title>',s,count=1,flags=re.S)
s=s.replace('INDEPENDENT CLASSROOM PROPOSAL / 2026','AN EXPLORATION OF OBJECTS &amp; STORIES',1)
s=s.replace('<p class="opening-intro">From the value of an everyday object to the power of women’s stories.</p>','<p class="opening-intro">An everyday ritual. A world of stories.</p>',1)
s=s.replace('<small>01 / PRODUCT &amp; RITUAL</small>','<small>01 / THE OBJECT</small>',1).replace('<small>02 / WOMEN’S LIBRARY</small>','<small>02 / THE LIBRARY</small>',1).replace('<small>03 / OUR CAMPAIGN</small>','<small>03 / THE PROPOSAL</small>',1)
css="""<style id="sensory-voyage-v23">
body.sensory-voyage{--voyage-paper:#eee8d9;--voyage-ink:#292a23;--voyage-rule:#b1a48d;--voyage-amber:#8b6541;--voyage-dark:#262821}
body.sensory-voyage #web-story{background:var(--voyage-paper);color:var(--voyage-ink)}
body.sensory-voyage.web-first:not(.vdeck-on) header{background:#eee8d9;border-bottom:1px solid #b9ad98;min-height:64px}
body.sensory-voyage.web-first:not(.vdeck-on) header .brand{font:400 31px/1 Georgia,serif;letter-spacing:-.06em}
body.sensory-voyage.web-first:not(.vdeck-on) header nav a{font-size:13px;letter-spacing:.01em}
#web-story .website-opening.voyage-opening{position:relative;isolation:isolate;min-height:calc(100vh - var(--web-nav-height,64px));background:#25261f;color:#f5ecda;grid-template-columns:minmax(0,1fr) minmax(0,.72fr);grid-template-rows:minmax(0,1fr) auto;align-items:center;gap:40px 6vw;padding:clamp(44px,5.5vw,98px) clamp(36px,7vw,130px) 28px}
#web-story .voyage-opening .voyage-atmosphere{position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(23,25,20,.96) 0%,rgba(23,25,20,.85) 32%,rgba(23,25,20,.48) 72%,rgba(23,25,20,.65)),url('media/1f7b04b67fb21eb9dd12.jpg') center 52%/cover no-repeat}
#web-story .voyage-opening .opening-copy{max-width:700px;align-self:center}
#web-story .voyage-opening .web-kicker{font:11px/1.5 Arial,sans-serif;letter-spacing:.2em;color:#d7b991;margin-bottom:32px}
#web-story .voyage-opening h1{font:400 clamp(54px,7.3vw,126px)/.97 Georgia,serif;letter-spacing:-.06em;margin:0 0 30px;text-wrap:balance}
#web-story .voyage-opening h1 em{font-weight:400;color:#dbc49e}
#web-story .voyage-opening .opening-intro{font:400 clamp(17px,1.7vw,27px)/1.45 Georgia,serif;max-width:26ch}
#web-story .voyage-opening .opening-team{font-size:12px;color:#e4d7be;margin-top:22px}
#web-story .voyage-opening .opening-links a{border:0;border-bottom:1px solid #b69a75;padding:9px 0;letter-spacing:.04em;color:#f5ecda;font-size:13px;background:none}
#web-story .voyage-opening .opening-images{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:center;min-width:0}
#web-story .voyage-opening .opening-images figure{margin:0;min-width:0}
#web-story .voyage-opening .opening-images figure:first-child{transform:translateY(-22px)}
#web-story .voyage-opening .opening-images img{height:clamp(220px,31vh,410px);width:100%;object-fit:contain;background:#e9e0ce}
#web-story .voyage-opening .opening-images figcaption{font-size:10px;letter-spacing:.14em;color:#f0dfc0;margin-top:9px}
#web-story .voyage-opening .opening-chapters{padding-top:18px;border-color:#ab987a}
#web-story .voyage-opening .opening-chapters a span{font-size:clamp(17px,1.9vw,30px)}
#web-story .voyage-opening .voyage-image-credit{grid-column:1/-1;font:10px/1.4 Arial,sans-serif;color:#e4d7be;letter-spacing:.04em;margin:0}
body.sensory-voyage #web-story .web-chapter{--vd-paper:#eee8d9;--vd-ink:#292a23;--vd-muted:#5b594e;--vd-rule:#b1a48d;--vd-accent:#795433}
body.sensory-voyage #web-story .web-chapter[data-tone=dark]{--vd-paper:#262821;--vd-ink:#eee8d9;--vd-muted:#d0c4af;--vd-rule:#766e60;--vd-accent:#d5b487}
body.sensory-voyage #web-story .wl-section:not(.dark){background:#eee8d9;color:#292a23}
body.sensory-voyage #web-story .wl-section.dark{background:#262821;color:#eee8d9}
#web-story .voyage-division{display:flex;align-items:center;gap:18px;font:11px/1.4 Arial,sans-serif;letter-spacing:.2em;margin-bottom:clamp(12px,2.4vh,28px);opacity:.8;text-transform:uppercase}
#web-story .voyage-division:after{content:'';height:1px;background:currentColor;opacity:.45;flex:1}
#web-story .visual-heading,#web-story .web-chapter .web-scene-title{letter-spacing:-.045em;text-wrap:balance}
#web-story .visual-keywords li{border-bottom-color:rgba(139,101,65,.45)}
#web-story .visual-gallery figure{position:relative}
#web-story .visual-gallery img{background:#dfd5c1}
#web-story .wl-section.dark .visual-gallery img{background:#35362d}
#web-story #wl-1 .visual-scene,#web-story #wl-7 .visual-scene{min-height:clamp(470px,70vh,780px)}
#web-story #wl-1 .visual-gallery figure:before,#web-story #wl-7 .visual-gallery figure:before{content:'';position:absolute;inset:-11px 11px 11px -11px;border:1px solid #9f9279;z-index:-1;pointer-events:none}
#web-story #wl-1 .visual-gallery,#web-story #wl-7 .visual-gallery{isolation:isolate}
#web-story #wl-1 .visual-gallery img{height:clamp(350px,59vh,650px)}
#web-story #wl-3 .visual-gallery img{height:clamp(320px,55vh,600px)}
#web-story #wl-4 .visual-gallery figure:nth-child(2){margin-top:25px}
#web-story #wl-4 .visual-gallery figure:nth-child(3){margin-top:50px}
#web-story #wl-4 .visual-gallery img{height:clamp(205px,36vh,420px)}
#web-story #wl-5 .visual-gallery figure{box-shadow:none;border:1px solid #b5a990;background:#f5efe1}
#web-story #wl-7 .visual-heading{max-width:12ch}
#web-story #wl-7 .visual-keywords li{border-bottom:1px solid #9d8b6f}
#web-story #wl-11 .visual-heading{font-size:clamp(64px,8vw,128px)}
#web-story .web-chapter .vd-main.film{background:#262821;color:#eee8d9}
#web-story .web-chapter .vd-main.film .vd-source,#web-story .web-chapter .vd-main.film .vd-label{color:#d4c4a9}
#web-story .web-chapter .vd-main.film video{box-shadow:0 0 0 1px #887b64,0 12px 42px #15150f55}
#web-story .web-chapter .vd-main.film .vd-sub{color:#e4d0ae}
#web-story .voyage-opening .opening-copy{animation:voyage-arrive .9s cubic-bezier(.2,.65,.3,1) both}
@keyframes voyage-arrive{from{opacity:.3;transform:translateY(15px)}to{opacity:1;transform:none}}
@media(max-width:850px){#web-story .website-opening.voyage-opening{grid-template-columns:1fr;grid-template-rows:auto;gap:25px;padding:42px 24px 25px}#web-story .voyage-opening .opening-images figure:first-child{transform:none}#web-story .voyage-opening .opening-images img{height:230px}#web-story #wl-4 .visual-gallery figure:nth-child(n){margin-top:0}#web-story .voyage-opening .voyage-atmosphere{background:linear-gradient(90deg,#25261fdb,#25261fa8),url('media/1f7b04b67fb21eb9dd12.jpg') center/cover no-repeat}}
@media(prefers-reduced-motion:reduce){#web-story .voyage-opening .opening-copy{animation:none!important}}
</style>"""
js="""<script id="sensory-voyage-behavior-v23">
(()=>{'use strict';
function init(){if(!document.body.classList.contains('library-editorial'))return false;
 const opening=document.getElementById('site-opening');opening.classList.add('voyage-opening');
 const background=document.createElement('div');background.className='voyage-atmosphere';background.setAttribute('aria-hidden','true');opening.prepend(background);
 const credit=document.createElement('p');credit.className='voyage-image-credit';credit.textContent='Atmospheric store concept · Student project, not an official Aesop campaign';opening.append(credit);
 for(const [id,label] of [['intro','Chapter I / Object & ritual'],['wl-1','Chapter II / The Women’s Library'],['wl-7','Chapter III / Voices in Every Neighborhood']]){
 const sec=document.getElementById(id),host=id==='intro'?sec.querySelector('.web-chapter .vd-copy'):sec.querySelector('.visual-scene>div:first-child');
 const rule=document.createElement('div');rule.className='voyage-division';rule.textContent=label;host.prepend(rule)
 }
 // Different existing campaign photographs for the recommendation and conclusion.
 const swaps=[['wl-6','be411f914dcb6084a72a.jpg','Malaysia · Existing campaign, context for the proposal'],['wl-10','e5c4bf2ca0d38e655dd8.jpg','Shanghai · Existing Women’s Library campaign']];
 for(const [id,file,caption] of swaps){const f=document.querySelector('#'+id+' .visual-gallery figure');const im=f.querySelector('img');im.src='media/'+file;im.alt=caption;f.querySelector('figcaption').textContent=caption}
 document.body.classList.add('sensory-voyage');return true
}
if(!init()){const ob=new MutationObserver(()=>{if(init())ob.disconnect()});ob.observe(document.body,{attributes:true,attributeFilter:['class']})}
})();</script>"""
s=s.replace('</body>',css+js+'</body>',1)
p.write_text(s)
print('V23 sensory voyage: original assets, editorial chapter rhythm, warm material palette, cinematic opening and film, no presentation UI')
