from pathlib import Path
import sys,re,urllib.request,json,html
site=Path(sys.argv[1]);p=site/'index.html';s=p.read_text();assert 'atelierMotionVideo' in s and 'vdMain' in s
old="img(document.querySelector('#compare .product-card.featured img').src)"
assert old in s;s=s.replace(old,"img(document.querySelector('#compare .product-card.featured img'))",1)
# Cache original retailer photos, retaining source hyperlinks and an explicit source manifest.
urls=list(dict.fromkeys(re.findall(r'<img[^>]+src="(https://(?:target\.scene7\.com|static\.thcdn\.com)/[^"\s]+)"',s)))
assert len(urls)==5,urls
photos={}
if '--fetch' in sys.argv:
 (site/'media').mkdir(exist_ok=True)
 for i,u in enumerate(urls):
  u=html.unescape(u);name=f'media/retailer-v7-{i+1}.jpg'
  req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'image/jpeg,image/*'})
  with urllib.request.urlopen(req,timeout=20) as r: data=r.read(8_000_001);ctype=r.headers.get_content_type()
  assert data[:3]==b'\xff\xd8\xff' and len(data)<8_000_000 and ctype.startswith('image/'),(i,ctype)
  (site/name).write_bytes(data);photos[u]=name
  s=re.sub(r'(<img\b[^>]*\bsrc=")'+re.escape(u)+r'(")',lambda m:m[1]+name+m[2],s)
  s=re.sub(r'(<img\b[^>]*\bsrc=")'+re.escape(html.escape(u,quote=True))+r'(")',lambda m:m[1]+name+m[2],s)
 (site/'media'/'retailer-v7-sources.json').write_text(json.dumps(photos,indent=2))
s=s.replace("const art=el('figure','vd-flag-art'), photo=img(source(d.imgs[0]));art.append(photo,el('figcaption','vd-flag-caption','CONCEPT PRODUCT PHOTOGRAPH / 01'));", "const art=el('figure','vd-flag-art'), photo=img(source(d.imgs[0]));const cap=el('figcaption','vd-flag-caption','CONCEPT PHOTOGRAPH / FALLBACK');const actual=new Image();actual.referrerPolicy='no-referrer';actual.onload=()=>{photo.src=actual.src;cap.textContent='RETAILER PRODUCT PHOTOGRAPH / 01'};actual.src=source('#compare .product-card.featured img').src;art.append(photo,cap);",1)
s=s.replace("el('small','',c.querySelector('h3').textContent),el('b','','$'+values[i][mode==='unit'?1:0].toFixed(2))", "el('small','',c.querySelector('h3').textContent),el('span','vd-variant',['Fresh Breeze · 7.5 fl oz','Original · 11 fl oz','Sea Minerals · 10 fl oz','Rain Water · 12.5 fl oz','Resurrection · 500 mL'][i]),el('b','','$'+values[i][mode==='unit'?1:0].toFixed(2))",1)
s=s.replace("function draw(){products.replaceChildren();", "function draw(){products.replaceChildren();copy.querySelector('.vd-sub').textContent=mode==='unit'?'Equal volume · Price per 100 mL':'Shelf price · Different bottle sizes';",1)
s=s.replace('<button id="vdNotes">Notes</button>','<button id="vdIndex">Contents</button><button id="vdNotes">Notes</button>',1)
needle="$('vdNotes').onclick=()=>modal(false);"
assert needle in s
s=s.replace(needle,"""$('vdIndex').onclick=()=>{lastModalTrigger=document.activeElement;main.querySelectorAll('video').forEach(v=>v.pause());const body=$('vdModalBody');body.replaceChildren();$('vdModalTitle').textContent='Presentation contents';const list=el('div','vd-index-list');slides.forEach((d,i)=>{const b=el('button','vd-index-item');b.append(el('small','',String(i+1).padStart(2,'0')),el('span','',d.title),el('small','',fmt(d.start)));if(i===index)b.setAttribute('aria-current','page');b.onclick=()=>{close();index=i;render()};list.append(b)});body.append(list);$('vdModal').hidden=false;$('vdClose').focus()};"""+needle,1)
s=s.replace("main.classList.add('vd-enter');", "main.classList.add('vd-enter');main.querySelectorAll('img').forEach(x=>{x.referrerPolicy='no-referrer'});main.setAttribute('aria-label',d.k+' — '+d.title);",1)
css='''
#vdeck{--vd-pad:clamp(26px,4.6vw,96px);--vd-paper:#f5f1e8;--vd-ink:#262820;--vd-muted:#55594e;--vd-rule:#c0b9a8;--vd-accent:#785436}
#vdeck .vd-main{gap:clamp(12px,2.5vh,28px)}#vdeck .vd-top,#vdeck .vd-bottom{min-height:46px}#vdeck .vd-top-right{gap:clamp(3px,.65vw,12px)}#vdeck .vd-top-right button{padding:8px 6px}#vdeck .vd-main h1{letter-spacing:-.045em;line-height:1.04}#vdeck .vd-main .vd-sub{line-height:1.36}#vdeck .vd-copy .vd-label{letter-spacing:.16em}#vdeck .vd-source{max-width:72ch}
/* 01: complete product, no cropped pump or base */
#vdeck .flagship .vd-flag-art{background:#f8f6ee;display:flex;align-items:center;justify-content:center;padding:clamp(20px,3vw,56px)}#vdeck .flagship .vd-flag-art .vd-art{object-fit:contain;object-position:center;transform:none;max-width:100%;max-height:100%;mix-blend-mode:multiply}#vdeck .flagship .vd-flag-art:after{display:none}#vdeck .vd-flag-caption{color:#45443c;text-shadow:none;right:22px;bottom:12px}#vdeck .vd-main.flagship.vd-enter .vd-flag-art .vd-art{animation:v7-reveal .65s ease-out both}@keyframes v7-reveal{from{opacity:.3;transform:translateY(5px)}to{opacity:1;transform:none}}
/* 02: cinema viewport and stable controls */
#vdeck .vd-main[data-scene="2"]{padding-bottom:12px}#vdeck #transformation .atelier-copy{max-width:27%;margin:0 0 10px 10px!important;padding:10px 13px!important}#vdeck #transformation .atelier-visual{background:#242119!important}#vdeck #transformation .atelier-controls{gap:10px}#vdeck #transformation video{object-fit:contain!important}
/* 03: equal visual weight, full packshots, compact ratio footer */
#vdeck .vd-main.compare .vd-market-layout{grid-template-columns:1fr;grid-template-rows:minmax(0,1fr) auto;gap:12px}#vdeck .vd-market-focus{background:none;color:var(--vd-ink);border-top:1px solid var(--vd-rule);overflow:visible}#vdeck .vd-market-focus .vd-art{display:none}#vdeck .vd-market-copy{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto;align-items:center;gap:12px 20px;padding:5px 0 0}#vdeck .vd-market-copy .vd-label,#vdeck .vd-market-copy .vd-source{color:var(--vd-muted)}#vdeck .vd-market-ratio{font-size:clamp(30px,3.3vw,60px);color:var(--vd-accent)}#vdeck .vd-market-copy .vd-source{margin:0;text-align:right}#vdeck .vd-products{gap:clamp(8px,1.8vw,26px)}#vdeck .vd-product{gap:4px;padding:3px 0 10px}#vdeck .vd-retail-photo{background:#fff;overflow:hidden;min-height:65px}#vdeck .vd-retail-photo img{object-fit:contain!important;padding:8px;max-width:100%;max-height:100%}#vdeck .vd-product .vd-variant{font-size:clamp(10px,.87vw,15px);color:var(--vd-muted);text-align:center;line-height:1.2}#vdeck .vd-market-layout .vd-product small{font-size:clamp(15px,1.25vw,22px)}#vdeck .vd-market-layout .vd-product b{font-size:clamp(28px,3.25vw,59px)}
/* 04–06: experience, film, product detail */
#vdeck .hero[data-scene="4"]>.vd-art{object-fit:contain;background:#e8e1d3}#vdeck .vd-main[data-scene="5"] .vd-film video{max-width:100%;object-fit:contain}#vdeck .vd-detail-art .vd-art{object-fit:contain;background:#a38c6f}#vdeck .vd-detail-art .vd-art{transition:transform .65s cubic-bezier(.2,.75,.2,1),transform-origin .65s cubic-bezier(.2,.75,.2,1)}#vdeck .vd-detail-hint{min-height:2.4em}
/* 07–11: evidence and chapter break */
#vdeck .vd-main[data-scene="7"] .vd-grid{margin:clamp(12px,3.5vh,44px) 0;gap:clamp(16px,3vw,48px)}#vdeck .vd-main[data-scene="7"] .vd-card{border-top:2px solid var(--vd-accent);padding-top:22px}#vdeck .hero[data-scene="8"]>.vd-art{object-fit:contain}#vdeck .hero[data-scene="9"]{grid-template-columns:.93fr 1.07fr}#vdeck .hero[data-scene="9"] h1{font-size:clamp(48px,7.6vw,128px)}#vdeck .hero[data-scene="10"]>.vd-art,#vdeck .hero[data-scene="11"]>.vd-art{object-fit:contain;background:#e5dfd0}
/* 12–13: no crop on social evidence; align captions */
#vdeck .gallery .vd-grid{gap:clamp(14px,2.2vw,36px)}#vdeck .gallery .vd-card{display:grid;grid-template-rows:minmax(0,1fr) auto auto;align-items:end;gap:8px}#vdeck .gallery .vd-card .vd-art{width:100%;height:100%;object-fit:contain;object-position:center}#vdeck .gallery[data-scene="13"] .vd-grid{align-items:center}#vdeck .gallery[data-scene="13"] .vd-card{grid-template-rows:minmax(0,1fr) auto auto;min-height:0;height:100%;align-content:center}#vdeck .gallery[data-scene="13"] .vd-card .vd-art{max-height:100%;align-self:center}
/* 14–19: typographic rhythm and complete original campaign creative */
#vdeck .tiles[data-scene="14"] .vd-grid,#vdeck .tiles[data-scene="17"] .vd-grid{margin:clamp(12px,4vh,45px) 0;align-items:start}#vdeck .tiles[data-scene="14"] .vd-card,#vdeck .tiles[data-scene="17"] .vd-card{border-top:2px solid var(--vd-accent);padding:clamp(16px,3vh,32px) 0}#vdeck .tiles[data-scene="14"] .vd-card span,#vdeck .tiles[data-scene="17"] .vd-card span{font-size:clamp(22px,2.7vw,44px)}#vdeck .feature[data-scene="15"] .vd-feature-art .vd-art,#vdeck .hero[data-scene="16"]>.vd-art{object-fit:contain}#vdeck .hero[data-scene="18"]>.vd-art{object-fit:contain;background:transparent}#vdeck .closing[data-scene="19"] h1{letter-spacing:-.06em;font-size:clamp(70px,10vw,165px)}
#vdeck .vd-index-list{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}#vdeck .vd-index-item{display:grid;grid-template-columns:24px minmax(0,1fr) auto;align-items:center;gap:12px;text-align:left;white-space:normal;border-bottom:1px solid #c0b9a8;padding:12px 0}#vdeck .vd-index-item[aria-current=page]{color:#785436;font-weight:700}#vdeck .vd-index-item small{font-variant-numeric:tabular-nums;font-size:11px}#vdeck .vd-index-item span{font-size:15px}
#vdeck .vd-main.vd-enter .vd-copy{animation:vd-editorial-in .28s cubic-bezier(.2,.7,.2,1) both}#vdeck .vd-main.vd-enter>.vd-art,#vdeck .vd-main.vd-enter>.vd-grid,#vdeck .vd-main.vd-enter>.vd-feature-art{animation:vd-editorial-art .42s cubic-bezier(.2,.7,.2,1) both}
@media(max-width:900px){#vdeck .vd-top,#vdeck .vd-bottom{padding-left:16px;padding-right:16px}#vdeck .vd-top #vdChapter{display:none}#vdeck .vd-main{padding-left:20px;padding-right:20px}#vdeck .vd-market-copy{grid-template-columns:auto auto 1fr}#vdeck .vd-market-copy .vd-source{display:none}#vdeck .vd-index-list{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){#vdeck .vd-main.vd-enter *,#vdeck .vd-main.vd-enter{animation:none!important;transition:none!important}}
body:not(.vdeck-on) main section img{max-width:100%}body:not(.vdeck-on) main section :is(button,a,select,input):focus-visible{outline:2px solid #a77b49;outline-offset:3px}
'''
s=s.replace('</body>','<style id="editorial-v7">'+css+'</style></body>',1).replace('</title>',' · Editorial V7</title>',1)
p.write_text(s)
print('V7 patched, cached photos:',len(photos))
