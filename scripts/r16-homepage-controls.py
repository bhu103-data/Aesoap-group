from pathlib import Path
import json,hashlib
site=Path('site');p=site/'index.html';r=site/'release.json';m=json.loads(r.read_text());manifest=json.loads(Path('aesoap-release.json').read_text())
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(p)==m['index_sha256'] and sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1 and 'r16-homepage-controls' not in s
f=Path('styles/r16-homepage-controls.html')
p.write_text(s.replace('</body>',f.read_text(encoding='utf-8')+'</body>'),encoding='utf-8')
m.update(index_sha256=sha(p),homepage_controls_revision='r16-candidate')
r.write_text(json.dumps(m,indent=2)+'\n')
q=Path('scripts/reference-281-r6-qa.py');s=q.read_text(encoding='utf-8');anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert s.count(anchor)==1
checks="""   hero.scroll_into_view_if_needed()
   assert page.locator('header .r16-nav a').count()==4
   assert page.locator('header .r16-nav a').evaluate_all("(a)=>a.every(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.left>=0&&r.right<=innerWidth+1})")
   assert hero.locator('.r16-primary').is_visible()
   assert page.locator('#art-catalogue').evaluate("(e)=>getComputedStyle(e).paddingLeft")=='0px'
   page.locator('header [data-r16-search]').click()
   assert page.locator('#r16-search').is_visible()
   page.locator('#r16-query').fill('film')
   assert page.locator('#r16-search li:visible').count()==1
   page.screenshot(path=f'qa-r16-{w}-search.png')
   page.locator('#r16-search .r16-close').click()
   hero.locator('.r16-primary').click()
   assert page.locator('#r12-product-dialog').is_visible()
   page.locator('#r12-product-dialog .r12-close').click()
   page.locator('header [data-r16-bag]').click()
   assert page.locator('#r8-bag-dialog').is_visible()
   page.locator('#r8-bag-dialog .r8-close').click()
   assert not page.evaluate("document.documentElement.scrollWidth>innerWidth+2")
   hero.scroll_into_view_if_needed()
   page.screenshot(path=f'qa-r16-{w}-home.png')
"""
q.write_text(s.replace(anchor,checks+anchor),encoding='utf-8')
