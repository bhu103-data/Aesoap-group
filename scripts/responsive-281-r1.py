from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
assert 'director-cut-v281' in s
assert s.count('view.inert=!wide.matches')==1
s=s.replace('view.inert=!wide.matches','view.inert=false').replace("wide.matches?'#art-catalogue':originalBrand","'#art-catalogue'")
start=s.index('<script id="v230-living-botanical-behavior"');end=s.index('</script>',start)
s=s[:start]+s[start:end].replace('(min-width:1050px) and (prefers-reduced-motion:no-preference)','(prefers-reduced-motion:no-preference)')+s[end:]
start=s.index('<script id="v281-legacy-link-fix"');end=s.index('</script>',start)+9
s=s[:start]+' <script>window.aesoapLegacyEntry=location.hash===\'#intro\';if(window.aesoapLegacyEntry){try{history.replaceState(history.state,\'\',location.pathname+\'?release=281-r1#ac-home\')}catch{location.hash=\'ac-home\'}};</script>'+s[end:]
patch='''<style id="responsive-281-r1">
#v281-cinematic-effects{display:none!important}
#web-story #art-catalogue .ac-butterfly{width:clamp(28px,4vw,60px)!important;filter:drop-shadow(1px 2px 1px #29140755)!important}
#web-story #art-catalogue .ac-butterfly-space[data-phase=rest] .ac-bf-rest{transform:none!important}
@media(min-width:1050px){#web-story #art-catalogue .ac-hero{height:clamp(300px,25vw,460px)!important}#web-story #art-catalogue .ac-hero .ac-scene{width:86%;height:auto;aspect-ratio:842/258;left:56%;bottom:0}#web-story #art-catalogue .ac-hero .ac-concept-scene{object-fit:contain!important;animation:none!important}#web-story #art-catalogue .ac-hero:before{background:linear-gradient(90deg,#201f13 0%,#201f13e8 14%,#201f1390 27%,transparent 44%,transparent 80%,#201f13ba 96%)} }
@media(max-width:1049px){
#web-story #art-catalogue{display:block!important;width:100%;max-width:100%;margin:0!important;overflow:hidden;position:relative;background:#29291d;color:#f7e9d0;font-family:Georgia,serif;scroll-margin-top:64px;isolation:isolate;text-align:left}
#art-catalogue .ac-frame{width:100%;overflow:hidden}
#art-catalogue .ac-hero{position:relative;overflow:hidden;isolation:isolate;display:flex!important;flex-direction:column;justify-content:flex-end;align-items:stretch;padding:0 0 24px!important;min-height:0!important;height:auto!important;background:#24271c}
#art-catalogue .ac-hero .ac-scene{position:relative!important;inset:auto!important;transform:none!important;width:100%!important;height:auto!important;aspect-ratio:842/258;min-height:0;z-index:0;background:#312b20;overflow:hidden}
#art-catalogue .ac-concept-scene{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:contain!important;max-width:none;display:block;animation:none!important}
#art-catalogue .ac-hero .ac-scene:after{content:'';position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 65% 25%,#f8da9440,transparent 65%);mix-blend-mode:screen;animation:mobile-sun 11s ease-in-out infinite alternate}
@keyframes mobile-sun{from{transform:translateX(-8%);opacity:.25}to{transform:translateX(8%);opacity:.85}}
#art-catalogue .ac-copy{position:relative!important;z-index:2;width:auto!important;max-width:none!important;padding:22px 22px 0!important;text-align:left!important}
#art-catalogue .ac-copy h1{font:400 clamp(36px,8vw,60px)/1.04 Georgia,serif!important;color:#f7e9d0!important;letter-spacing:-.035em;margin:5px 0 10px!important}
#art-catalogue .ac-kicker{font:600 10px/1.4 Arial,sans-serif!important;letter-spacing:.15em;color:inherit!important;margin:0 0 8px!important}
#art-catalogue .ac-deck{font:italic 16px/1.45 Georgia,serif!important;color:#f1e4c9!important;margin:0 0 12px!important}
#art-catalogue .ac-cta{display:inline-flex!important;gap:10px;align-items:center;padding:12px 14px!important;background:#792b22;color:#fff0d9!important;text-decoration:none;border:1px solid #b18b66;font:600 11px/1.4 Arial,sans-serif!important;letter-spacing:.08em}
#art-catalogue .ac-rail{display:flex!important;position:relative!important;inset:auto!important;width:auto!important;max-width:none!important;gap:8px;flex-wrap:wrap;padding:15px 22px 0;z-index:3}
#art-catalogue .ac-rail a{font:500 11px/1.3 Arial,sans-serif;color:#f1e4c9!important;padding:6px 8px;border:1px solid #ab9471;text-decoration:none}
#art-catalogue .ac-hero-index,#art-catalogue .ac-edges{display:none!important}
#art-catalogue .ac-scroll{display:block;color:inherit;font:11px Arial,sans-serif;margin-top:10px}
#art-catalogue .ac-concept-credit{position:absolute;top:4px;right:8px;font:9px Arial,sans-serif;color:#fff0d9;z-index:3}
#art-catalogue .ac-band,#art-catalogue .ac-finale{display:grid!important;grid-template-columns:minmax(0,1fr)!important;gap:16px!important;min-height:0!important;padding:24px 20px!important;position:relative;isolation:isolate;overflow:hidden;background:#e5d0b1;color:#35271a;border-top:1px solid #9e825f}
#art-catalogue .ac-band h2,#art-catalogue .ac-finale h2{font:400 29px/1.08 Georgia,serif!important;color:inherit!important;margin:0 0 8px!important}
#art-catalogue .ac-band p,#art-catalogue .ac-finale p{color:inherit;font:15px/1.45 Georgia,serif!important;margin:6px 0 12px!important}
#art-catalogue .ac-gallery{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;min-width:0}
#art-catalogue .ac-gallery a{min-width:0;position:relative;display:block;text-decoration:none;color:inherit}
#art-catalogue .ac-gallery img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
#art-catalogue .ac-gallery span{display:block;font:11px/1.25 Arial,sans-serif;padding:5px 0}
#art-catalogue .ac-notes{display:grid;gap:6px}#art-catalogue .ac-notes div{display:flex;gap:8px}#art-catalogue .ac-notes small{display:block}
#art-catalogue .ac-exhibition{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;min-width:0}
#art-catalogue .ac-product{min-width:0;text-decoration:none;color:inherit;text-align:center;background:#f4e3c9;padding:9px}
#art-catalogue .ac-pack{height:100px;display:flex;align-items:flex-end;justify-content:center}#art-catalogue .ac-pack img{height:100%;max-width:100%;object-fit:contain}
#art-catalogue .ac-plinth strong,#art-catalogue .ac-plinth small{display:block;white-space:normal}#art-catalogue .ac-modes button{padding:9px;font-size:12px}
#art-catalogue .ac-library{background:#29291d;color:#f5e7cc}#art-catalogue .ac-editorial{display:grid;grid-template-columns:1fr;gap:12px}#art-catalogue .ac-editorial img{width:100%;max-height:280px;object-fit:cover}
#art-catalogue .ac-credit{padding:14px 20px;font:11px/1.5 Arial,sans-serif;background:#29291d;color:#f7e9d0}#art-catalogue .ac-credit a{display:block;color:inherit}
#art-catalogue .ac-butterfly-space.ac-butterfly-active{display:block!important;z-index:3}#web-story #art-catalogue .ac-butterfly{width:clamp(23px,6vw,40px)!important}
}
@media(prefers-reduced-motion:reduce){#art-catalogue .ac-hero .ac-scene:after{animation:none!important}}
</style><script id="responsive-281-r1-entry">
(()=>{const q=new URLSearchParams(location.search),legacy=window.aesoapLegacyEntry||location.hash==='#intro';let touched=false;for(const e of ['pointerdown','keydown','wheel','touchstart'])window.addEventListener(e,()=>touched=true,{once:true,passive:true});function show(){const hero=document.getElementById('ac-home');if(!hero||!legacy||touched)return;try{history.replaceState(history.state,'',location.pathname+'?release=281-r1#ac-home')}catch{location.hash='ac-home'}window.scrollTo({top:0,behavior:'instant'})}function init(){if(!legacy)return;requestAnimationFrame(()=>requestAnimationFrame(show));if(document.readyState!=='complete')window.addEventListener('load',()=>{show();setTimeout(show,150);setTimeout(show,650);setTimeout(show,1300)},{once:true})}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init()})();
</script>'''
assert s.count('</body>')==1
s=s.replace('</body>',patch+'\n</body>');p.write_text(s,encoding='utf-8')
