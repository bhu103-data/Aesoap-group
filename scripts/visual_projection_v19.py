from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
assert 'Visual Editorial V18' in s and 'id="transformation"' not in s
needle="main.classList.add('vd-enter');main.querySelectorAll('img').forEach(x=>{x.referrerPolicy='no-referrer'});"
assert s.count(needle)==1
s=s.replace(needle,"""if(document.body.classList.contains('vdeck-on')&&document.body.classList.contains('visual-v18')){
const visual=document.querySelector('#'+d.src+' .visual-scene');
if(visual){const clone=visual.cloneNode(true);clone.querySelectorAll('[id]').forEach(e=>e.removeAttribute('id'));clone.querySelectorAll('img').forEach(e=>{e.loading='eager'});const h=clone.querySelector('h2');if(h){const title=el('h1',h.className,h.textContent);h.replaceWith(title)}clone.querySelectorAll('.web-closing-links').forEach(e=>e.remove());main.className='vd-main v19-visual';main.replaceChildren(clone)}
else if(d.src==='reviews'){const visual=document.querySelector('#reviews .visual-review-layout');if(visual){const clone=visual.cloneNode(true);clone.querySelectorAll('[id],details').forEach(e=>{if(e.tagName==='DETAILS')e.remove();else e.removeAttribute('id')});clone.querySelectorAll('img').forEach(e=>{e.loading='eager'});main.className='vd-main v19-review';main.replaceChildren(copy,clone)}}
}
"""+needle,1)
css="""<style id="visual-projection-v19">
#vdeck .vd-main.v19-visual{display:grid;grid-template-columns:1fr;grid-template-rows:minmax(0,1fr);padding:clamp(20px,3.3vw,64px);align-items:stretch;overflow:auto}
#vdeck .v19-visual .visual-scene{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(18px,3vw,60px);align-items:center;min-height:0;width:100%;height:100%}
#vdeck .v19-visual .visual-scene.wide{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr) auto;gap:12px}
#vdeck .v19-visual .visual-eyebrow{font:600 11px/1.3 Arial,sans-serif;letter-spacing:.16em;opacity:.75;margin:0 0 16px}
#vdeck .v19-visual h1.visual-heading{font:400 clamp(32px,4.7vw,76px)/1.04 Georgia,serif;letter-spacing:-.04em;margin:0;max-width:15ch}
#vdeck .v19-visual .wide h1.visual-heading{max-width:30ch;font-size:clamp(32px,4vw,60px)}
#vdeck .v19-visual .visual-keywords,#vdeck .v19-review .visual-keywords{display:flex;flex-wrap:wrap;gap:0 16px;list-style:none;padding:0;margin:18px 0 0}
#vdeck .v19-visual .visual-keywords li,#vdeck .v19-review .visual-keywords li{font:400 clamp(15px,1.45vw,24px)/1.35 Georgia,serif;padding:7px 0;border-bottom:1px solid currentColor}
#vdeck .v19-visual .wide .visual-keywords{margin-top:6px}
#vdeck .v19-visual .visual-gallery{display:grid;grid-template-columns:repeat(var(--visual-count,1),minmax(0,1fr));align-items:center;gap:clamp(10px,1.5vw,24px);min-width:0;min-height:0}
#vdeck .v19-visual .visual-gallery figure{margin:0;min-width:0;min-height:0;display:flex;flex-direction:column}
#vdeck .v19-visual .visual-gallery img{display:block;width:100%;height:clamp(220px,51vh,600px);object-fit:contain;background:rgba(165,149,123,.09)}
#vdeck .v19-visual .wide .visual-gallery img{height:clamp(175px,34vh,400px)}
#vdeck .v19-visual .visual-gallery figcaption,#vdeck .v19-visual .visual-v18-evidence{font:11px/1.4 Arial,sans-serif;opacity:.8;margin-top:8px}
#vdeck .vd-main.v19-review{display:grid;grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:14px;padding:clamp(20px,3vw,55px);overflow:auto}
#vdeck .v19-review .visual-review-layout{display:grid;grid-template-columns:.75fr 1.25fr;gap:28px;align-items:center;min-height:0}
#vdeck .v19-review .visual-review-layout>figure{margin:0;background:#f8f6ee}
#vdeck .v19-review .visual-review-layout>figure img{display:block;width:100%;height:clamp(180px,38vh,450px);object-fit:contain;mix-blend-mode:multiply}
#vdeck .v19-review .visual-review-layout>figure figcaption{font-size:11px;color:#55594e;padding:7px}
#vdeck .v19-review .visual-review-copy .vd-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0}
#vdeck .v19-review .visual-review-copy .vd-card{padding:12px 0;min-height:0}
#vdeck .v19-review .visual-review-copy .vd-card strong{font-size:clamp(24px,3.3vw,52px)!important}
#vdeck .v19-review .visual-review-copy .vd-card span{font-size:12px}
body.visual-v18.vdeck-on #vdeck .v9-question,body.visual-v18.vdeck-on #vdeck .brand-timeline li div span,body.visual-v18.vdeck-on #vdeck .v9-retail-cue,body.visual-v18.vdeck-on #vdeck .v9-film-cue,body.visual-v18.vdeck-on #vdeck .v9-value-signals span,body.visual-v18.vdeck-on #vdeck .v9-audience-signals span,body.visual-v18.vdeck-on #vdeck .v9-bridge{display:none}
@media(max-height:750px){#vdeck .v19-visual .wide .visual-gallery img{height:clamp(155px,30vh,300px)}#vdeck .v19-visual .visual-keywords li{padding:4px 0}#vdeck .v19-visual .visual-eyebrow{margin-bottom:8px}}
</style>"""
s=s.replace('</body>',css+'</body>',1).replace(' · Visual Editorial V18</title>',' · Visual Presentation V19</title>',1)
p.write_text(s)
print('V19: visual website and slide mode aligned; source data and film preserved')
