from pathlib import Path
import json,hashlib
site=Path('site');p=site/'index.html';r=site/'release.json';m=json.loads(r.read_text());manifest=json.loads(Path('aesoap-release.json').read_text())
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(p)==m['index_sha256'] and sha(site/m['film'])==m['film_sha256'] and sha(site/manifest['caption'])==manifest['caption_sha256']
s=p.read_text(encoding='utf-8');assert s.count('</body>')==1 and 'r19-rockery-matcha' not in s
p.write_text(s.replace('</body>',Path('styles/r19-rockery-matcha.html').read_text(encoding='utf-8')+'</body>'),encoding='utf-8')
m.update(index_sha256=sha(p),rockery_matcha_revision='r19-separate-scene')
r.write_text(json.dumps(m,indent=2)+'\n')
q=Path('scripts/reference-281-r6-qa.py');s=q.read_text(encoding='utf-8')
anchor="   page.screenshot(path=f'qa-r6-{w}-homepage-r7.png')"
assert s.count(anchor)==1
checks="""   hero.scroll_into_view_if_needed()
   rock=hero.locator('.r11-rockery')
   stream=hero.locator('.r11-stream')
   assert rock.get_attribute('transform')==stream.get_attribute('transform')
   assert rock.get_attribute('data-r19-placement')=='left-foreground'
   assert hero.locator('.r19-matcha .r19-powder').count()==1
   assert hero.locator('.r19-ripple').count()==2
   scene_bounds=hero.locator('.r7-frame').bounding_box()
   rb=rock.bounding_box()
   assert rb['x']+rb['width']<scene_bounds['x']+scene_bounds['width']*.45,(rb,scene_bounds)
   assert rb['y']+rb['height']>scene_bounds['y']+scene_bounds['height']*.85,(rb,scene_bounds)
   assert hero.locator('.r19-matcha .r19-powder').get_attribute('href')==hero.locator('.r7-frame .ac-concept-scene').get_attribute('src')
   page.screenshot(path=f'qa-r19-{w}-rockery-matcha.png')
"""
q.write_text(s.replace(anchor,checks+anchor),encoding='utf-8')
