from pathlib import Path
import hashlib,json,re,shutil
site=Path('site');p=site/'index.html';r=site/'release.json';manifest=json.loads(Path('aesoap-release.json').read_text());m=json.loads(r.read_text())
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(p)==m['index_sha256'] and sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
assert (site/'media/v240-dapple-shadow.webp').is_file() and (site/'media/v240-dapple-light.webp').is_file()
s=p.read_text(encoding='utf-8')
previous=m['entry_revision']
revision='281-'+m['index_sha256'][:12]+'-light-sync'
old='media/home-reading-plate-r7.webp'
assert sha(site/old)==m['homepage_plate_sha256']
new='media/home-reading-'+m['homepage_plate_sha256'][:16]+'.webp'
shutil.copyfile(site/old,site/new)
assert s.count(old)>=1
s=s.replace(old,new)
# Maintain existing R13 route behavior and its build-generated browser tests.
assert previous in s
s=s.replace(previous,revision)
q=Path('scripts/reference-281-r6-qa.py')
qtext=q.read_text(encoding='utf-8')
assert previous in qtext
q.write_text(qtext.replace(previous,revision),encoding='utf-8')
# Normalize direct entry before legacy scripts run; preserve tracking and other chapters.
early="""<script id="aesoap-light-entry">(()=>{const u=new URL(location.href);const home=['','#intro','#ac-home','#site-opening'].includes(u.hash);u.searchParams.set('release','__REV__');if(home)u.hash='ac-home';try{history.replaceState(history.state,'',u.href)}catch(_){}document.documentElement.dataset.aesoapRelease='__REV__';if(home)window.addEventListener('load',()=>{let touched=false;for(const e of ['pointerdown','touchstart','wheel','keydown'])window.addEventListener(e,()=>{touched=true},{once:true,passive:true});function show(){const hero=document.getElementById('ac-home');if(!hero||touched)return;const h=document.querySelector('header');const off=h&&['fixed','sticky'].includes(getComputedStyle(h).position)?h.getBoundingClientRect().height:0;window.scrollTo({top:Math.max(0,hero.getBoundingClientRect().top+window.scrollY-off),behavior:'instant'})}requestAnimationFrame(()=>requestAnimationFrame(show));setTimeout(show,350);setTimeout(show,900)},{once:true});})();</script>""".replace('__REV__',revision)
assert s.count('</head>')==1
s=s.replace('</head>',early+'</head>')
fragment="""<style id="photographic-light-sync">
/* Fixed photo plate; only the projected light on the receiving surfaces moves. */
#art-catalogue .r11-light-layer{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:1}
#art-catalogue .r11-light-layer svg{display:block;width:100%;height:100%;overflow:hidden}
#art-catalogue .r11-sun-gain{mix-blend-mode:screen;animation:r11-sun-gain 12s ease-in-out infinite alternate}
#art-catalogue .r11-shadow-pass{mix-blend-mode:multiply;animation:r11-shadow-pass 12s ease-in-out infinite alternate}
#art-catalogue .r11-dapple-drift{animation:r11-drift 14s ease-in-out infinite alternate}
#art-catalogue .r11-window-glass{mix-blend-mode:screen;animation:r11-glass 12s ease-in-out infinite alternate}
#art-catalogue .r11-candle-pool{mix-blend-mode:screen;animation:r11-candle 3.1s ease-in-out infinite}
#art-catalogue .r11-candle-pool:nth-child(2){animation-delay:-1.17s;animation-duration:4.1s}
#art-catalogue .r11-candle-pool:nth-child(3){animation-delay:-2.13s;animation-duration:3.7s}
#art-catalogue .r11-candle-core{transform-box:fill-box;transform-origin:50% 100%;animation:r11-core 1.6s ease-in-out infinite alternate}
#art-catalogue .r11-table-glint{mix-blend-mode:screen;animation:r11-candle 3.1s ease-in-out infinite}
#art-catalogue .ac-hero:not([data-r7-active=true]) .r11-light-layer *,#art-catalogue .ac-hero[data-r8-paused=true] .r11-light-layer *{animation-play-state:paused!important}
#art-catalogue .r8-scene #window-light,#art-catalogue .r8-scene #candle-sources{display:none!important}
#art-catalogue .ac-hero .ac-photo-shadow{display:none!important}
/* Keep existing reduced-motion gate marker attached but hide its old visual. */
@keyframes r11-sun-gain{0%{opacity:.22}33%{opacity:.46}63%{opacity:.29}100%{opacity:.64}}
@keyframes r11-shadow-pass{0%{opacity:.48}33%{opacity:.22}63%{opacity:.39}100%{opacity:.12}}
@keyframes r11-drift{0%{transform:translate(-22px,-8px)}38%{transform:translate(4px,6px)}66%{transform:translate(18px,-1px)}100%{transform:translate(31px,11px)}}
@keyframes r11-glass{0%{opacity:.14}33%{opacity:.29}63%{opacity:.18}100%{opacity:.4}}
@keyframes r11-candle{0%,100%{opacity:.52}19%{opacity:.8}39%{opacity:.62}61%{opacity:.9}81%{opacity:.69}}
@keyframes r11-core{0%{transform:scale(.87,.92) rotate(-2deg);opacity:.71}43%{transform:scale(.99,1.13) rotate(3deg);opacity:.92}100%{transform:scale(.96,.96) rotate(-1deg);opacity:.78}}
@media(max-width:1049px){#web-story #art-catalogue .ac-hero .ac-scene{aspect-ratio:1672/941!important;width:100%!important}#web-story #art-catalogue .ac-hero .r7-frame{width:100%!important;left:0!important;top:0!important;transform:none!important}#web-story #art-catalogue .ac-hero .r8-actions{display:flex!important;visibility:visible!important;flex-wrap:wrap!important}}
@media(prefers-reduced-motion:reduce){#art-catalogue .r11-light-layer{display:none!important}}
</style>
<script id="photographic-light-sync-js">
(()=>{'use strict';function init(){const h=document.querySelector('#art-catalogue .ac-hero'),f=h?.querySelector('.r7-frame');if(!f||f.querySelector('.r11-light-layer'))return;const layer=document.createElement('div');layer.className='r11-light-layer';layer.setAttribute('aria-hidden','true');
/* Coordinates measured on the original 1672x941 plate. The window is right of
   the reader, the wall is left of the window. Do not paint over the product
   label, reader's face, window mullions or the foreground solid flowers. */
layer.innerHTML='<svg viewBox="0 0 1672 941" xmlns="http://www.w3.org/2000/svg"><defs><filter id="r11-soft"><feGaussianBlur stdDeviation="13"/></filter><radialGradient id="r11-lamp"><stop stop-color="#ffdb9b" stop-opacity=".52"/><stop offset=".42" stop-color="#eaa75a" stop-opacity=".23"/><stop offset="1" stop-color="#d18d45" stop-opacity="0"/></radialGradient><radialGradient id="r11-flame"><stop stop-color="#fff9d7" stop-opacity=".93"/><stop offset=".55" stop-color="#ffcf79" stop-opacity=".4"/><stop offset="1" stop-color="#f4a444" stop-opacity="0"/></radialGradient><linearGradient id="r11-window-gradient" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff2c1" stop-opacity=".18"/><stop offset="1" stop-color="#ffdb9e" stop-opacity=".02"/></linearGradient><mask id="r11-wall"><path d="M655 36 Q790 0 969 14 L992 379 L966 662 L886 628 L811 488 L699 474 L660 362Z" fill="white" filter="url(#r11-soft)"/><ellipse cx="719" cy="542" rx="99" ry="115" fill="black" filter="url(#r11-soft)"/></mask><mask id="r11-window-mask"><path d="M1032 196L1098 194L1100 470L1030 470Z M1371 194L1458 194L1455 466L1370 466Z M1031 478L1095 478L1093 644L1030 644Z M1371 478L1453 478L1450 624L1370 624Z" fill="white" filter="url(#r11-soft)"/></mask><mask id="r11-table-mask"><path d="M815 808 L1655 808 L1660 861 Q1320 885 800 852Z" fill="white" filter="url(#r11-soft)"/></mask></defs><g class="r11-window-glass" mask="url(#r11-window-mask)"><rect x="1000" y="130" width="500" height="550" fill="url(#r11-window-gradient)"/></g><g mask="url(#r11-wall)"><g class="r11-sun-gain"><image class="r11-dapple-drift" href="media/v240-dapple-light.webp" x="534" y="13" width="550" height="750" preserveAspectRatio="xMidYMid slice"/></g><g class="r11-shadow-pass"><image class="r11-dapple-drift" href="media/v240-dapple-shadow.webp" x="534" y="13" width="550" height="750" preserveAspectRatio="xMidYMid slice"/></g></g><g><g class="r11-candle-pool"><ellipse cx="275" cy="305" rx="43" ry="54" fill="url(#r11-lamp)"/><ellipse class="r11-candle-core" cx="275" cy="296" rx="3" ry="9" fill="url(#r11-flame)"/></g><g class="r11-candle-pool"><ellipse cx="474" cy="756" rx="52" ry="52" fill="url(#r11-lamp)"/><ellipse class="r11-candle-core" cx="474" cy="740" rx="4" ry="10" fill="url(#r11-flame)"/></g><g class="r11-candle-pool"><ellipse cx="1534" cy="710" rx="94" ry="82" fill="url(#r11-lamp)"/><ellipse class="r11-candle-core" cx="1534" cy="647" rx="5" ry="15" fill="url(#r11-flame)"/></g></g><g class="r11-table-glint" mask="url(#r11-table-mask)"><ellipse cx="1529" cy="816" rx="92" ry="18" fill="url(#r11-lamp)"/></g></svg>';
f.append(layer);h.dataset.release='__REV__';const credit=document.querySelector('#art-catalogue .ac-credit');if(credit&&!credit.querySelector('.r11-version')){const small=document.createElement('small');small.className='r11-version';small.textContent='Website release __REV__';small.style.display='block';credit.append(small)}
}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init()})();
</script>""".replace('__REV__',revision)
assert s.count('</body>')==1
p.write_text(s.replace('</body>',fragment+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),entry_revision=revision,public_revision=revision,homepage_plate_path=new,lighting_revision='photo-light-1')
r.write_text(json.dumps(m,indent=2)+'\n')
