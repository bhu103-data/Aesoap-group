from pathlib import Path
import sys,re,json
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def patch(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
# Remove the obsolete transformation DOM, keep its static concept photograph only for the product-detail fallback.
a=s.index('<div class="morph-feature" id="transformation">');b=s.index('<div class="actions">',a)
s=s[:a]+'<img hidden id="atelierBottle" alt="Original concept product photograph" src="media/01f76a5892d6052b5eab.jpg">'+s[b:]
# The no-JavaScript version uses the same single 48.55-second film, never a second animation.
a=s.index('<div class="film-intro">');b=s.index('</section>',a)
s=s[:a]+'''<div class="film-intro"><h2>The price paradox.</h2><p>48.55 seconds · original English captions</p></div><video id="story" controls playsinline preload="none" poster="media/price-paradox-v10.jpg" src="media/price-paradox-v11.mp4" style="width:100%;max-width:1080px;aspect-ratio:16/9" aria-label="The price paradox, 48.55-second film"></video><p>Independent student work · Creator satire, not verified pricing.</p></div>'''+s[b:]
for marker in ['const aesopAssets=','const films={editorial:','const $=id=>document.getElementById(id),c=$']:
 matches=[m for m in re.finditer(r'<script\b[^>]*>(.*?)</script>',s,re.S) if marker in m.group(1)]
 assert len(matches)==1,(marker,len(matches))
 m=matches[0];s=s[:m.start()]+s[m.end():]
patch(", morph=$('transformation'), marker=document.createComment('original morph position');morph.before(marker);",";")
patch("if(morph.parentElement!==marker.parentElement){$('atelierReset').click();marker.after(morph);}","")
a=s.index("else if(d.kind==='morph'){");b=s.index("else if(d.kind==='film'){",a);s=s[:a]+s[b:]
patch("if(main.contains(morph)&&$('morphPlay').getAttribute('aria-label')==='Pause transformation')$('morphPlay').click();","")
patch("if(d.src==='intro'&&d.kind==='morph')body.prepend(el('p','','Play the refined twelve-second transformation. Explain that this is a visual metaphor for perceived value.'));","")
patch("originalLink=el('a','','Original film ↗')","originalLink=el('a','','Open film ↗')")
patch("originalLink.href='media/6f95781b3108587fccd4.mp4'","originalLink.href='media/price-paradox-v11.mp4'")
patch("if(!video.dataset.fallback){video.dataset.fallback='1';video.src=originalLink.href;video.poster=original.poster;status.textContent='Original film fallback · 43.55 s';video.load()}else status.textContent='Film unavailable. Open the original film link.'","status.textContent='Film unavailable. Open the same film directly or reload.'")
patch("const offset=video.dataset.fallback?-2.5:0;video.currentTime=Math.max(0,Math.min(video.duration||48.55,time+offset));","video.currentTime=Math.max(0,Math.min(video.duration||48.55,time));")
patch("const time=video.currentTime+(video.dataset.fallback?2.5:0);","const time=video.currentTime;")
patch(" · Website Edition V12</title>"," · Website Edition V13</title>")
# Do not alter the approved film, timings, group content or archived source files.
assert 'id="transformation"' not in s and 'id="compatAnimation"' not in s and 'data-film=' not in s
assert 'media/6f95781b3108587fccd4.mp4' not in s
p.write_text(s)
print('One 48.55-second film; obsolete animation components and alternate player removed')
