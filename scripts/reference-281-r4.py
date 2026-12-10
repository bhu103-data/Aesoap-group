from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def section(id, pairs):
 global s
 start=s.index('<script id="'+id+'"');end=s.index('</script>',start)
 q=s[start:end]
 for a,b in pairs:
  assert q.count(a)==1,(id,a,q.count(a))
  q=q.replace(a,b)
 s=s[:start]+q+s[end:]
section('v250-optical-relight',[("(min-width:1050px) and (prefers-reduced-motion:no-preference)","(prefers-reduced-motion:no-preference)"),('layer.width=field.width=source.naturalWidth;layer.height=field.height=source.naturalHeight;', 'const maxW=innerWidth<600?420:innerWidth<1050?620:source.naturalWidth;layer.width=field.width=Math.min(source.naturalWidth,maxW);layer.height=field.height=Math.round(source.naturalHeight*layer.width/source.naturalWidth);'),('wind=[1.95*Math.sin(q*.83)+.62*Math.sin(q*1.49+.2),.75*Math.sin(q*.73+.5)+.25*Math.sin(q*1.21)];','wind=[(1.95*Math.sin(q*.83)+.62*Math.sin(q*1.49+.2))*w/source.naturalWidth,(.75*Math.sin(q*.73+.5)+.25*Math.sin(q*1.21))*h/source.naturalHeight];'),('if(dt>=40||frames===0)','if(dt>=(innerWidth<1050?66:40)||frames===0)'),("flowerPixels})","flowerPixels,renderSize:[layer.width,layer.height]})")])
section('v160-catalogue-behavior',[("target.scrollIntoView({block:'start',behavior:'instant'});","target.scrollIntoView({block:'start',behavior:a.closest('.ac-rail')&&!matchMedia('(prefers-reduced-motion:reduce)').matches?'smooth':'instant'});")])
section('v170-overview-navigation',[("if(!wide.matches)return;const target=Math.min(innerHeight*.24,180);","const target=Math.max(document.querySelector('header')?.getBoundingClientRect().bottom||0,Math.min(innerHeight*.24,180));"),("sections[i].scrollIntoView({block:'start',behavior:reduced.matches?'instant':'smooth'})","try{history.replaceState(history.state,'',rail[i].hash)}catch(_){}sections[i].scrollIntoView({block:'start',behavior:reduced.matches?'instant':'smooth'})")])
css='''<style id="reference-281-r4">
/* Keep flower, light and insect in one optical coordinate space on every viewport. */
#web-story #art-catalogue .ac-butterfly{filter:brightness(var(--ac-wing-exposure,1)) drop-shadow(.7px 1.5px 1px #29140750)!important}
#art-catalogue .ac-rail a[aria-current="location"]{color:#fff0d5!important;text-shadow:0 0 9px #c39a5250}
#art-catalogue .ac-rail a:focus-visible{outline-offset:2px}
@media(max-width:1049px) and (prefers-reduced-motion:no-preference){
#art-catalogue .ac-relight-canvas.ac-relight-active{display:block}
#art-catalogue .ac-scene.ac-relighting .ac-concept-scene{visibility:hidden}
#art-catalogue .ac-scene.ac-relighting:after{animation:none!important;opacity:0!important}
#art-catalogue .ac-relight-canvas{filter:brightness(1.11) contrast(1.035);}
#art-catalogue .ac-rail a[aria-current="location"]{background:#7b2d2388;border-color:#c9a87e}
}
@media(prefers-reduced-motion:reduce){#art-catalogue .ac-butterfly-space{display:none!important}#art-catalogue .ac-hero .ac-scene:after{animation:none!important}}
</style>
'''
assert s.count('</body>')==1
p.write_text(s.replace('</body>',css+'</body>'),encoding='utf-8')
