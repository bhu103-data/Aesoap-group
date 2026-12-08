from pathlib import Path
import sys,re,json
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
def patch(a,b):
 global s
 assert s.count(a)==1,(a[:140],s.count(a))
 s=s.replace(a,b,1)
# Scope to the first eight scenes; preserve all original notes, images and group slides.
patch('"title": "An everyday object. An extraordinary ritual.", "sub": "Resurrection Aromatique Hand Wash"','"title": "The art of the everyday.", "sub": "Resurrection Aromatique Hand Wash"')
patch("el('p','vd-flag-meta','500 mL · Historical price'),el('p','vd-flag-note'","el('p','vd-flag-meta','500 mL · Historical price'),el('p','v9-question','Why pay more for an everyday ritual?'),el('p','vd-flag-note'")
)
patch('"title": "From soap to ritual.", "sub": "$2 → Aesop"','"title": "From soap to ritual.", "sub": "An ordinary object. A new perception."')
patch("12-second material study · Artistic metaphor, not manufacturing.","12-second material study · $2 illustrative · A SOAP → AESOP is a creator’s wordplay, not brand history.")
# The comparison uses the same rounded historical unit prices on the page.
patch("const values=[[1.29,.58],[2.49,.77],[3.89,1.32],[5.29,1.43],[49,9.8]];","const values=[[1.29,.58],[2.49,.77],[3.89,1.32],[5.29,1.43],[49,9.8]];const names=['Softsoap','Dial','Method','Mrs. Meyer’s'];")
patch("focusCopy.append(el('span','vd-label','THE PRICE PARADOX'),el('strong','vd-market-ratio','16.9×'),el('span','','Aesop vs. Softsoap per 100 mL'),el('p','vd-source','Historical snapshot · retailer product photographs'));","""const ratio=el('strong','vd-market-ratio','16.9×'),summary=el('span','v9-compare-summary',''),benchmark=el('select','v9-benchmark');benchmark.setAttribute('aria-label','Choose a comparison brand');names.forEach((name,i)=>{const o=el('option','',name);o.value=String(i);benchmark.append(o)});const label=el('label','v9-benchmark-label','Compare with');label.append(benchmark);function updateRatio(){const i=Number(benchmark.value);ratio.textContent=(9.8/values[i][1]).toFixed(1)+'×';summary.textContent='Aesop · $'+(9.8-values[i][1]).toFixed(2)+' more / 100 mL'}benchmark.onchange=updateRatio;focusCopy.append(label,ratio,summary,el('p','vd-source','Always per 100 mL · Historical snapshot'));updateRatio();""")
patch("el('p','brand-bridge','Discover → Experience → Decide')","el('p','brand-bridge','Discover → Experience → Decide'),el('p','v9-retail-cue','Design makes the ritual tangible.')")
patch("copy.append(el('p','vd-source','Original English-captioned story · satire, not verified pricing.'))","copy.append(el('p','vd-source','Original English-captioned story · satire, not verified pricing.'),el('p','v9-film-cue','Packaging → Identity → Ritual'))")
# Actual product image when available; retain the original concept as a clearly labeled fallback.
patch("const art=el('figure','vd-detail-art'), photo=img(source('#atelierBottle'));art.append(photo);","const art=el('figure','vd-detail-art'), photo=img(source('#atelierBottle'));art.append(photo);")
patch("copy.append(tabs,hint,el('p','vd-source','Visual interpretation · original concept photograph'));main.append(art);choose(0);","""const credit=el('p','vd-source','Concept photograph · visual interpretation');const facts=el('div','v9-value-signals');[['Scent','Mandarin · rosemary · cedar'],['Design','Amber bottle · quiet label'],['Experience','A ritual at the sink'],['Identity','Gifting · personal meaning']].forEach(([a,b])=>{const item=el('div');item.append(el('strong','',a),el('span','',b));facts.append(item)});copy.append(tabs,hint,facts,credit);main.append(art);choose(0);const real=new Image();real.onload=()=>{photo.src=real.src;credit.textContent='Retailer product photograph · experience and identity are hypotheses';art.classList.add('v9-real-product')};real.src=source('#compare .product-card.featured img').src;""")
patch('["1,164+", "Historical reviews"]','["1,164", "Historical Bloomingdale’s reviews"]')
patch("else if(d.src==='audience')copy.append(el('p','vd-source','Concept visual · not documentary evidence'))","""else if(d.src==='audience'){main.classList.add('v9-audience');const signals=el('div','v9-audience-signals');[['Matcha','Understated design'],['HYROX','A post-workout ritual'],['Self-gifting','A small daily indulgence']].forEach(([a,b])=>{const item=el('div');item.append(el('strong','',a),el('span','',b));signals.append(item)});copy.append(signals,el('p','v9-bridge','From personal identity to shared culture.'),el('p','vd-source','Concept visual · hypotheses to test, not proven segments'))}""")
patch(' · Editorial V8</title>',' · Editorial V9</title>')
css='''<style id="product-story-v9">
#vdeck .flagship[data-scene="1"] .vd-flag-art{padding:clamp(12px,1.8vw,32px);background:#f8f6ee}#vdeck .flagship[data-scene="1"] .vd-flag-art .vd-art{width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply}#vdeck .v9-question{font:400 clamp(16px,1.5vw,26px)/1.25 Georgia,serif;color:#e4d9c4;margin:10px 0}
#vdeck .vd-main[data-scene="2"] .vd-source{max-width:82ch;font-size:clamp(10px,.9vw,15px)}
#vdeck .v9-benchmark-label{display:flex;flex-direction:column;gap:3px;text-transform:uppercase;font-size:10px;letter-spacing:.1em;color:var(--vd-muted)}#vdeck .v9-benchmark{font:inherit;font-size:13px;letter-spacing:0;text-transform:none;color:var(--vd-ink);background:transparent;border:1px solid var(--vd-rule);padding:6px;max-width:150px;border-radius:0}#vdeck .v9-compare-summary{font-size:clamp(12px,1.15vw,19px)}#vdeck .v9-retail-cue{font-size:clamp(12px,1vw,16px);margin:5px 0;color:var(--vd-muted)}
#vdeck .vd-main[data-scene="5"] .vd-film{min-height:0}#vdeck .vd-main[data-scene="5"] .vd-film video{object-fit:contain;max-height:100%;background:#151713}#vdeck .v9-film-cue{font:400 clamp(13px,1.1vw,19px)/1.2 Georgia,serif;margin:4px 0;color:#e5dcc8}
#vdeck .v9-value-signals{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px;margin:10px 0}#vdeck .v9-value-signals>div{border-top:1px solid #9c9280;padding-top:7px}#vdeck .v9-value-signals strong,#vdeck .v9-value-signals span{display:block}#vdeck .v9-value-signals strong{font:400 clamp(15px,1.25vw,21px)/1.2 Georgia,serif}#vdeck .v9-value-signals span{font-size:clamp(10px,.85vw,14px);line-height:1.25;margin-top:4px}#vdeck .vd-detail-art.v9-real-product{background:#f8f6ee}#vdeck .vd-detail-art.v9-real-product .vd-art{object-fit:contain;background:#f8f6ee;mix-blend-mode:multiply}
#vdeck .v9-audience-signals{display:grid;gap:0;margin:clamp(14px,2vh,26px) 0}#vdeck .v9-audience-signals>div{display:grid;grid-template-columns:1fr 1.2fr;gap:10px;align-items:center;padding:clamp(8px,1.5vh,17px) 0;border-top:1px solid var(--vd-rule)}#vdeck .v9-audience-signals strong{font:400 clamp(18px,2.1vw,35px)/1.1 Georgia,serif}#vdeck .v9-audience-signals span{font-size:clamp(13px,1.15vw,19px);color:var(--vd-muted)}#vdeck .v9-bridge{font:400 clamp(16px,1.45vw,23px)/1.2 Georgia,serif;color:var(--vd-accent)}
@media(max-height:740px){#vdeck .v9-question{margin:4px 0}#vdeck .v9-value-signals{margin:6px 0;gap:5px 10px}#vdeck .v9-value-signals>div{padding-top:4px}#vdeck .v9-retail-cue{display:none}#vdeck .v9-audience-signals{margin:10px 0}}
</style>'''
patch('</body>',css+'</body>')
p.write_text(s)
print('V9 first eight scenes refined; no changes to group slide content or timing')
