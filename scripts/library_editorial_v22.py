from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
assert 'final-website-v21' in s and s.count('media/price-paradox-v20.mp4')==3
a="'wl-6':'#wl-6','wl-7':'#wl-6','wl-8':'#wl-6','wl-9':'#wl-6','wl-10':'#wl-6','wl-11':'#wl-6'"
b="'wl-6':'#wl-1','wl-7':'#wl-7','wl-8':'#wl-7','wl-9':'#wl-7','wl-10':'#wl-7','wl-11':'#wl-7'"
assert s.count(a)==1;s=s.replace(a,b,1)
# Remove duplicate proposal-specific observer; one navigation state controller.
a="""const nav=document.querySelector('body > header nav');const proposal=nav.querySelector('a[href="#wl-7"]');
 if(proposal){const observer=new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting)proposal.setAttribute('aria-current','location')}},{threshold:.3});observer.observe(document.getElementById('wl-7'))}"""
assert s.count(a)==1;s=s.replace(a,'',1)
s=s.replace("video.preload='metadata'","video.preload='none'")
css="""<style id="library-editorial-v22">
#web-story #wl-4 .visual-gallery,#web-story #wl-5 .visual-gallery{align-items:start}
#web-story #wl-4 .visual-gallery figure{border-top:1px solid currentColor;padding-top:12px}
#web-story .visual-gallery figure .library-topic{font:400 clamp(20px,2vw,32px)/1.1 Georgia,serif;margin:14px 0 5px;letter-spacing:-.025em}
#web-story .visual-gallery figure .library-words{font:13px/1.5 Arial,sans-serif;margin:7px 0;opacity:.88}
#web-story #wl-5 .visual-gallery figure{padding:14px;background:#eee9df;color:#262820}
#web-story .library-zoom{display:block;width:100%;border:0;padding:0;background:transparent;cursor:zoom-in;position:relative}
#web-story .library-zoom:focus-visible{outline:2px solid #9d784f;outline-offset:4px}
#web-story .library-zoom::after{content:'+';position:absolute;right:9px;bottom:9px;display:grid;place-items:center;width:30px;height:30px;background:#f5f1e8;color:#322a20;font:21px/1 Georgia,serif;border:1px solid #a69b88;pointer-events:none}
#library-photo-dialog{width:min(94vw,1400px);max-width:none;max-height:94vh;margin:auto;background:#f5f1e8;color:#262820;border:1px solid #a69b88;padding:18px}
#library-photo-dialog::backdrop{background:#171713d9}
#library-photo-dialog .library-dialog-top{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:12px}
#library-photo-dialog button{background:transparent;border:1px solid #a69b88;border-radius:0;padding:8px 12px;color:#262820;font:14px Arial,sans-serif}
#library-photo-dialog img{display:block;max-width:100%;width:auto;max-height:76vh;height:auto;margin:auto;object-fit:contain}
#library-photo-dialog p{font:13px/1.5 Arial,sans-serif;margin:0}
#web-story .final-film-caption{width:min(100%,calc((100vh - 245px)*16/9));margin:0 auto}
#web-story .web-chapter .vd-main.film video{box-shadow:0 12px 45px #0002}
#web-story #wl-7 .visual-keywords{display:grid;grid-template-columns:1fr;gap:0}
#web-story #wl-7 .visual-keywords li{font-size:clamp(20px,2.25vw,36px);padding:14px 0}
@media(max-width:850px){#web-story .final-film-caption{width:100%}}
</style>"""
js="""<script id="library-editorial-behavior-v22">
(()=>{'use strict';
function init(){if(!document.body.classList.contains('final-website'))return false;
 // Structural legacy header controls were needed during initial rendering only.
 document.querySelectorAll('header .web-header-actions,header #present').forEach(e=>e.remove());
 const topics={
 'wl-4':[['Shanghai','Complimentary books · No purchase required'],['Sounds of Sisterhood','Voice recordings · Audio collage'],['Malaysia','Local writers · Independent bookstores']],
 'wl-5':[['Celebration','Women’s stories · Return requests'],['Access & representation','Melbourne · A question of inclusion']]
 };
 for(const [id,items] of Object.entries(topics)){
 document.querySelectorAll('#'+id+' .visual-gallery figure').forEach((f,i)=>{
 const [title,words]=items[i];const h=document.createElement('h3'),p=document.createElement('p');h.className='library-topic';h.textContent=title;p.className='library-words';p.textContent=words;f.append(h,p);
 })}
 const dialog=document.createElement('dialog');dialog.id='library-photo-dialog';dialog.setAttribute('aria-label','Campaign image');const top=document.createElement('div');top.className='library-dialog-top';const caption=document.createElement('p'),close=document.createElement('button');close.type='button';close.textContent='Close';top.append(caption,close);const large=document.createElement('img');dialog.append(top,large);document.body.append(dialog);
 let trigger=null;close.onclick=()=>dialog.close();dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});dialog.addEventListener('close',()=>{large.removeAttribute('src');trigger?.focus()});
 if(typeof dialog.showModal==='function')document.querySelectorAll('#wl-4 .visual-gallery img,#wl-5 .visual-gallery img,#wl-8 .visual-gallery img').forEach(im=>{const button=document.createElement('button');button.className='library-zoom';button.type='button';button.setAttribute('aria-label','Enlarge: '+im.alt);im.before(button);button.append(im);button.onclick=()=>{trigger=button;large.src=im.currentSrc||im.src;large.alt=im.alt;caption.textContent=im.alt;dialog.showModal();close.focus()}});
 const v=document.querySelector('#parody .web-chapter video');
 if(v){v.preload='none';if('IntersectionObserver'in window){const o=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting)){v.preload='metadata';o.disconnect()}},{rootMargin:'500px 0px'});o.observe(v)}else v.preload='metadata'}
 document.body.classList.add('library-editorial');return true;
}
if(!init()){const ob=new MutationObserver(()=>{if(init())ob.disconnect()});ob.observe(document.body,{attributes:true,attributeFilter:['class']})}
})();</script>"""
s=s.replace('</body>',css+js+'</body>',1)
p.write_text(s)
print('V22: original library imagery, readable case keywords, image magnification, clean navigation and deferred film loading')
