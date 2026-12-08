from pathlib import Path
import sys,re
p=Path(sys.argv[1])/'index.html';s=p.read_text()
assert 'Website Presentation V20' in s and s.count('media/price-paradox-v20.mp4')==3
# Remove the public presentation overlay and its behavior, retaining the earlier
# render pipeline and all group materials as an inaccessible archive.
s,n=re.subn(r'<style id="website-present-v20">.*?</style><div id="web-presentation-controls".*?</div><script id="website-present-behavior-v20">.*?</script>','',s,flags=re.S)
assert n==1
s=s.replace("$('web-present').onclick=openDeck;","",1)
s=s.replace('<a data-part="2" href="#validation">Appendix</a>','',1)
s=s.replace('<a data-part="6" href="#wl-6">Proposal</a>','<a data-part="6" href="#wl-7">Our campaign</a>',1)
s=s.replace('<span>Beier Hu</span></a><a href="#wl-1">','<span>Object &amp; ritual</span></a><a href="#wl-1">',1).replace('<span>Minji Jung</span></a><a href="#wl-7">','<span>Women’s voices</span></a><a href="#wl-7">',1).replace('<span>Minji Kim</span></a></nav>','<span>Every neighborhood</span></a></nav>',1)
s=s.replace(' · Original commercial analysis retained as an optional appendix.','.',1)
s=s.replace(' · Website Presentation V20</title>',' · Object &amp; Ritual</title>',1)
css="""<style id="final-website-v21">
body #web-story [data-appendix=true],body.web-first.web-appendix #web-story [data-appendix=true],body #vdeck,body #vdReturn,body .slide-controls,body #wlTiming,body #present,body .web-header-actions,body #web-present,body #web-fullscreen,body #web-story .wl-tools,body #web-story .visual-v18-detail,body #web-story .web-chapter>.notes,body #web-story .wl-appendix-link{display:none!important}
body.web-first:not(.vdeck-on) header{justify-content:space-between;min-height:58px}
body.web-first:not(.vdeck-on) header nav{flex:0 1 auto;gap:clamp(12px,2.3vw,34px)}
#web-story .opening-chapters a span{font-size:clamp(17px,1.7vw,28px)}
#web-story .web-chapter .vd-main.film{display:grid;grid-template-columns:1fr;grid-template-rows:auto auto;gap:18px;min-height:0;padding:clamp(28px,4vw,64px)}
#web-story .web-chapter .vd-main.film>.vd-copy{display:grid;grid-template-columns:1fr auto;align-items:end;gap:5px 25px}
#web-story .web-chapter .vd-main.film .vd-label{grid-column:1/-1}
#web-story .web-chapter .vd-main.film .web-scene-title{font-size:clamp(36px,4.5vw,74px);margin:0;max-width:24ch}
#web-story .web-chapter .vd-main.film .vd-sub{margin:0;color:inherit}
#web-story .web-chapter .vd-main.film .vd-source{grid-column:1/-1;margin:5px 0 0}
#web-story .web-chapter .vd-main.film .vd-film{grid-template-rows:auto;max-width:none;gap:0;background:none}
#web-story .web-chapter .vd-main.film video{display:block;width:min(100%,calc((100vh - 245px)*16/9));height:auto;max-height:none;aspect-ratio:16/9;margin:0 auto;object-fit:contain;background:#171713}
#web-story .final-film-caption{display:flex;justify-content:space-between;gap:12px;max-width:100%;padding:9px 0 0;font:12px/1.4 Arial,sans-serif;color:inherit;opacity:.85}
#web-story #wl-1{background:#262820;color:#f4ecda}
#web-story #wl-1 .visual-scene{grid-template-columns:minmax(0,.72fr) minmax(0,1.28fr);min-height:clamp(480px,72vh,850px)}
#web-story #wl-1 .visual-gallery img{height:clamp(340px,62vh,760px);background:#34362c}
#web-story #wl-1 .visual-heading{font-size:clamp(52px,6.8vw,112px);max-width:10ch}
#web-story #wl-3 .visual-gallery img{height:clamp(330px,60vh,720px)}
#web-story #wl-4 .visual-gallery{gap:24px}
#web-story #wl-4 .visual-gallery img{height:clamp(230px,42vh,480px)}
#web-story #wl-5 .visual-gallery img{height:clamp(260px,45vh,510px);background:#eee9df}
#web-story #wl-7 .visual-gallery img,#web-story #wl-8 .visual-gallery img{height:clamp(320px,58vh,690px)}
#web-story #wl-11 .visual-heading{font-size:clamp(64px,8vw,130px)}
#web-story #wl-11 .visual-gallery img{height:clamp(240px,43vh,500px)}
#web-story .visual-gallery figcaption{font-size:11px;letter-spacing:.035em}
#web-story .library-label{font:11px/1.5 Arial,sans-serif;letter-spacing:.15em;color:inherit;opacity:.8;margin:0 0 12px}
#web-story .visual-scene .visual-heading{max-width:15ch}
#web-story #wl-4 .visual-scene .visual-heading,#web-story #wl-5 .visual-scene .visual-heading{max-width:24ch}
@media(max-width:850px){#web-story .web-chapter .vd-main.film>.vd-copy{grid-template-columns:1fr}#web-story .web-chapter .vd-main.film video{width:100%}#web-story #wl-1 .visual-scene{grid-template-columns:1fr}#web-story #wl-1 .visual-gallery img{height:320px}}
</style>"""
js="""<script id="final-website-behavior-v21">
(()=>{'use strict';
function finish(){
 if(!document.body.classList.contains('visual-v18'))return false;
 document.body.classList.remove('vdeck-on','web-presenting','web-appendix');
 for(const e of document.querySelectorAll('#vdeck,#vdReturn,.slide-controls,#wlTiming,#present,.web-header-actions,#web-story .wl-tools,#web-story .visual-v18-detail,#web-story .web-chapter>.notes,#web-story [data-appendix=true]')){e.hidden=true;e.inert=true}
 document.querySelectorAll('#web-story .wl-appendix-link').forEach(e=>{e.hidden=true;e.inert=true});
 const scene=document.querySelector('#parody .web-chapter .vd-main'),film=scene.querySelector('.vd-film'),video=film.querySelector('video');
 film.querySelectorAll('.v11-chapters,.v10-film-actions').forEach(e=>e.remove());
 video.controls=true;video.preload='metadata';video.setAttribute('playsinline','');
 const caption=document.createElement('div');caption.className='final-film-caption';const a=document.createElement('span'),b=document.createElement('span');a.textContent='The Price Paradox · Short film';b.textContent='48.55 s · English captions';caption.append(a,b);film.append(caption);
 const labels={'wl-1':'01 / THE WOMEN’S LIBRARY','wl-2':'02 / THE BRAND','wl-3':'03 / THE INITIATIVE','wl-4':'04 / GLOBAL STORIES','wl-5':'05 / COMMUNITY VOICES','wl-6':'06 / ACCESS & REPRESENTATION','wl-7':'07 / OUR PROPOSAL','wl-8':'08 / CAMPAIGN CREATIVE','wl-9':'09 / MEASURING IMPACT','wl-10':'10 / THE SHARED STORY','wl-11':'11 / THANK YOU'};
 for(const [id,label] of Object.entries(labels)){const n=document.querySelector('#'+id+' .visual-eyebrow');if(n)n.textContent=label}
 const w=document.querySelector('#wl-1 .visual-heading');if(w)w.textContent='The Women’s Library.';
 const w2=document.querySelector('#wl-3 .visual-heading');if(w2)w2.textContent='Books. Voices. Community.';
 const nav=document.querySelector('body > header nav');const proposal=nav.querySelector('a[href="#wl-7"]');
 if(proposal){const observer=new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting)proposal.setAttribute('aria-current','location')}},{threshold:.3});observer.observe(document.getElementById('wl-7'))}
 document.body.classList.add('final-website');return true;
}
if(!finish()){const o=new MutationObserver(()=>{if(finish())o.disconnect()});o.observe(document.body,{attributes:true,attributeFilter:['class']})}
})();
</script>"""
# Keep the old structural nodes because the existing site builder references them,
# but leave them inaccessible and without a public entry. The film is untouched.
s=s.replace('</body>',css+js+'</body>',1)
assert 'id="web-presentation-controls"' not in s and 'id="website-present-behavior-v20"' not in s
p.write_text(s)
print('Final website V21: ordinary scrolling only, clean native film player, refined library, original materials retained privately in source')
