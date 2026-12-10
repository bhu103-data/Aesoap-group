from pathlib import Path
import hashlib, json
site=Path('site')
p=site/'index.html'
r=site/'release.json'
manifest=json.loads(Path('aesoap-release.json').read_text())
m=json.loads(r.read_text())
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert m['visual_revision']=='281-r6'
assert sha(p)==m['index_sha256']=='326e5ba680f908500755309f4899e2027881c6b0b5acc647cf1c7a8795817d79'
assert sha(site/m['film'])==m['film_sha256']
assert sha(site/manifest['caption'])==manifest['caption_sha256']
assert (site/manifest['caption']).read_bytes().count(b'-->')==28
# Preserve the existing caption renderer and default presentation. Restore an
# accessible native track only if the film currently lacks the approved VTT.
frag="""<script id="reference-281-r6-caption-access">
(()=>{'use strict';function attach(){const v=document.querySelector('#parody .vd-film video');if(!v)return;const src=__CAPTION__;const url=new URL(src,document.baseURI).href;if([...v.querySelectorAll('track')].some(t=>t.src===url))return;const t=document.createElement('track');t.kind='subtitles';t.srclang='en';t.label='English';t.src=url;v.append(t)}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',attach,{once:true});else attach();window.addEventListener('load',attach,{once:true});})();
</script>
""".replace('__CAPTION__',json.dumps(manifest['caption']))
s=p.read_text(encoding='utf-8')
assert s.count('</body>')==1 and 'reference-281-r6-caption-access' not in s
p.write_text(s.replace('</body>',frag+'</body>'),encoding='utf-8')
assert sha(site/m['film'])==m['film_sha256']
assert sha(site/manifest['caption'])==manifest['caption_sha256']
m.update(index_sha256=sha(p),caption_access_revision='r6.1')
r.write_text(json.dumps(m,indent=2)+'\n')
