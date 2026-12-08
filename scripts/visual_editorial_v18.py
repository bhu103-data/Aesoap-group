from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
assert 'Cinema Edition V17' in s and 'id="transformation"' not in s
css="""<style id="visual-editorial-v18">
body.visual-v18 #web-story .wl-section{min-height:calc(100vh - var(--web-nav-height,64px))!important;display:grid;align-items:center;padding:clamp(28px,4vw,72px)!important}
body.visual-v18 #web-story .wl-section>.wl-inner{width:100%;max-width:1540px;margin:auto;display:block}
#web-story .visual-scene{display:grid;grid-template-columns:minmax(0,.78fr) minmax(0,1.22fr);gap:clamp(24px,5vw,96px);align-items:center;min-height:clamp(440px,65vh,800px)}
#web-story .visual-scene.wide{grid-template-columns:1fr;gap:24px;align-content:center}
#web-story .visual-heading{margin:0;max-width:13ch;font:400 clamp(42px,5.5vw,95px)/1.02 Georgia,serif;letter-spacing:-.055em}
#web-story .visual-eyebrow{font:600 11px/1.4 Arial,sans-serif;letter-spacing:.16em;text-transform:uppercase;opacity:.75;margin:0 0 24px}
#web-story .visual-keywords{display:flex;flex-wrap:wrap;gap:0 18px;margin:26px 0 0;padding:0;list-style:none}
#web-story .visual-keywords li{font:400 clamp(17px,1.65vw,27px)/1.4 Georgia,serif;padding:8px 0;border-bottom:1px solid currentColor}
#web-story .visual-gallery{display:grid;grid-template-columns:repeat(var(--visual-count,1),minmax(0,1fr));gap:clamp(12px,2vw,32px);align-items:center;min-width:0}
#web-story .visual-gallery figure{margin:0;min-width:0}
#web-story .visual-gallery img{display:block;width:100%;height:clamp(300px,55vh,690px);object-fit:contain;background:rgba(166,150,125,.10)}
#web-story .visual-gallery figcaption{font:12px/1.5 Arial,sans-serif;letter-spacing:.04em;margin-top:10px;opacity:.83}
#web-story .wide .visual-gallery img{height:clamp(230px,38vh,430px)}
#web-story .wide .visual-heading{max-width:24ch}
#web-story .wide .visual-keywords{margin-top:12px}
#web-story .visual-v18-detail{margin:18px 0 0;border-top:1px solid currentColor;font-size:14px;opacity:.9}
#web-story .visual-v18-detail>summary{cursor:pointer;padding:12px 0;font:12px/1.4 Arial,sans-serif;letter-spacing:.035em}
#web-story .visual-v18-detail>div{padding:20px 0}
#web-story .visual-v18-detail[open]{opacity:1}
#web-story .visual-v18-detail .wl-tools{display:none}
#web-story .visual-v18-detail .wl-grid img{max-height:220px}
#web-story .visual-v18-evidence{font:11px/1.4 Arial,sans-serif;opacity:.8;margin-top:12px}
body.visual-v18 #web-story .wl-section .wl-tools{margin-top:12px}
body.visual-v18 #web-story .web-chapter .vd-main{min-height:clamp(500px,calc(100vh - var(--web-nav-height,64px) - 20px),960px)}
body.visual-v18 #web-story .web-chapter .vd-main .web-scene-title{font-size:clamp(39px,5vw,90px);max-width:16ch;line-height:1.02}
body.visual-v18 #web-story .web-chapter .vd-main.compare .web-scene-title,body.visual-v18 #web-story .web-chapter .vd-main.film .web-scene-title{max-width:30ch}
body.visual-v18 #web-story .web-chapter .vd-main .vd-sub{font-size:clamp(16px,1.5vw,24px)}
body.visual-v18 #web-story .web-chapter .vd-main.compare .vd-retail-photo{height:clamp(220px,29vh,370px)}
body.visual-v18 #web-story .web-chapter .vd-main .vd-source{font-size:11px}
body.visual-v18 #web-story .web-chapter .vd-main.film video{max-height:67vh}
#web-story .visual-review-layout{display:grid;grid-template-columns:.75fr 1.25fr;gap:clamp(24px,5vw,72px);align-items:center;width:100%}
#web-story .visual-review-layout>figure{margin:0;background:#f8f6ee}
#web-story .visual-review-layout>figure img{display:block;width:100%;height:clamp(280px,44vh,520px);object-fit:contain;mix-blend-mode:multiply}
#web-story .visual-review-layout>figure figcaption{font:11px/1.3 Arial,sans-serif;padding:10px;color:#55594e}
#web-story .visual-review-copy .vd-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
#web-story .visual-review-copy .vd-grid .vd-card strong{font-size:clamp(24px,3.3vw,55px)!important}
#web-story .visual-review-copy .vd-grid .vd-card span{font-size:12px}
#web-story .visual-review-copy .visual-keywords{margin-top:24px}
#web-story .visual-review-copy .vd-voices{grid-template-columns:1fr}
#web-story .visual-review-copy .vd-voice blockquote{font-size:22px;min-height:0}
#web-story .visual-short{display:none}
#web-story .visual-photo-label{font-size:11px}
@media(max-width:850px){#web-story .visual-scene,#web-story .visual-review-layout{grid-template-columns:1fr;gap:20px}#web-story .visual-gallery{grid-template-columns:1fr}#web-story .visual-gallery img{height:300px}#web-story .visual-heading{font-size:42px}}
@media(prefers-reduced-motion:reduce){#web-story .visual-scene *{animation:none!important}}
</style>"""
js="""<script id="visual-editorial-behavior-v18">
(()=>{'use strict';const $=id=>document.getElementById(id),make=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e};
const base='media/';
const campaign='91a6dc0311bd20d8dfae.jpg',brand='205db9f9eb2e873d885e.jpg',creative='a15344b829d2a4998b56.jpg',product='retailer-v7-5.jpg';
const configs=[
 ['Women’s voices.',['Women’s writing','Community','Social media'],[[campaign,'Original Women’s Library campaign photograph']],false],
 ['Aesop.',['1987 · Melbourne','Gender-neutral skincare','Women’s Library'],[[brand,'Original group brand photograph']],false],
 ['A library for women’s voices.',['Women authors','Complimentary books','Talks & signings'],[[campaign,'Original campaign photograph']],false],
 ['Three campaigns.',['Books','Audio','Local stories'],[['e5c4bf2ca0d38e655dd8.jpg','Shanghai · Instagram · 2023'],['3be01d9f591d4bb2ef14.jpg','Sounds of Sisterhood · Audio · 2022'],['be411f914dcb6084a72a.jpg','Malaysia · Voices Unbound · 2024']],true],
 ['What audiences say.',['Celebration','Return requests','Melbourne · Access'],[['93391967d972d03668d5.jpg','Positive feedback · Original screenshot'],['fe26756e1eada8ad5beb.jpg','Questions & criticism · Original screenshot']],true],
 ['Make stories accessible.',['Online reading & audio','More cities & local writers','Transparent selection'],[[campaign,'Original campaign photograph · Context for recommendations']],false],
 ['Voices in Every Neighborhood.',['WATCH · Local writers','READ · Free reading list','JOIN · Events & feedback'],[[creative,'Original group campaign creative · Proposal']],false],
 ['From post to participation.',['Local women writers','Online reading list','Digital access'],[[creative,'Original proposed social media creative']],false],
 ['Measure what matters.',['Reel saves & shares','Reading-list clicks','Attendance & books','Access & representation'],[[creative,'Campaign creative · Proposed metrics, not actual results']],false],
 ['Stories belong everywhere.',['Books','Digital storytelling','Participation','Accessibility'],[[campaign,'Original Women’s Library campaign photograph']],false],
 ['Thank you.',['Beier Hu','Minji Jung','Minji Kim'],[[product,'Aesop · Retailer photograph'],[campaign,'Women’s Library · Original campaign photograph']],false]
];
function figure(file,caption){const f=make('figure'),im=make('img');im.src=base+file;im.alt=caption;im.loading='lazy';im.decoding='async';f.append(im,make('figcaption','',caption));return f}
function keywords(words){const list=make('ul','visual-keywords');for(const word of words)list.append(make('li','',word));return list}
function details(label){const d=make('details','visual-v18-detail');d.append(make('summary','',label));return d}
function group(){for(let i=0;i<configs.length;i++){const sec=$('wl-'+(i+1)),inner=sec.querySelector('.wl-inner'),tools=inner.querySelector('.wl-tools'),[title,words,photos,wide]=configs[i];const original=[...inner.children].filter(e=>e!==tools);const archive=details('Full content & source context');const archived=make('div');original.forEach(e=>archived.append(e));archive.append(archived);
const layout=make('div','visual-scene'+(wide?' wide':''));const copy=make('div');copy.append(make('p','visual-eyebrow',('0'+(i+8)).slice(-2)+' / WOMEN’S LIBRARY'));const heading=make('h2','visual-heading',title);heading.id='visual-wl-heading-'+(i+1);copy.append(heading,keywords(words));const gallery=make('div','visual-gallery');gallery.style.setProperty('--visual-count',photos.length);photos.forEach(([file,caption])=>gallery.append(figure(file,caption)));layout.append(copy,gallery);if(i===4)layout.append(make('p','visual-v18-evidence','Instagram screenshots supplied in the original group presentation; posts not independently reverified.'));if(i===8)copy.append(make('p','visual-v18-evidence','Proposed measures · No campaign results yet.'));if(i===10){const links=archived.querySelector('.web-closing-links');if(links)copy.append(links.cloneNode(true))}sec.setAttribute('aria-labelledby',heading.id);inner.prepend(layout);inner.append(archive)}}
function hide(q){document.querySelectorAll('#web-story .web-chapter '+q).forEach(e=>{e.classList.add('visual-short');e.setAttribute('aria-hidden','true')})}
function productScenes(){hide('.v9-question');hide('.brand-timeline li div span');hide('.v9-retail-cue');hide('.v9-film-cue');hide('.v9-value-signals span');hide('.v9-audience-signals span');hide('.v9-bridge');
const flagship=$('intro').querySelector('.web-chapter .vd-copy');flagship.insertBefore(keywords(['Ritual','Identity','Value']),flagship.querySelector('.vd-flag-go'));
const reviews=$('reviews').querySelector('.web-chapter .vd-main'),grid=reviews.querySelector('.vd-grid'),voices=reviews.querySelector('.vd-voices'),source=reviews.querySelector(':scope>.vd-source');const row=make('div','visual-review-layout'),copy=make('div','visual-review-copy');const f=figure(product,'Retailer product photograph');const quotes=details('Read original buyer excerpts & sources');quotes.append(voices);copy.append(grid,keywords(['Scent','Ritual','Price']),quotes,source);row.append(f,copy);reviews.append(row);
}
function init(){if(!document.body.classList.contains('web-first'))return false;group();productScenes();document.body.classList.add('visual-v18');return true}
if(!init()){const ob=new MutationObserver(()=>{if(init())ob.disconnect()});ob.observe(document.body,{attributes:true,attributeFilter:['class']})}
})();</script>"""
s=s.replace('</body>',css+js+'</body>',1).replace(' · Cinema Edition V17</title>',' · Visual Editorial V18</title>',1)
p.write_text(s)
print('V18 visual-first website; original group HTML, templates, timings and sole film unchanged')
