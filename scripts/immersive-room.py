"""Assemble the first-person shot using the existing original color plate."""
from hashlib import sha256
import json
from pathlib import Path
from shutil import copy2

here=Path('experiences/reading-room')
site=Path('site')
index=site/'index.html'
manifest=site/'release.json'
release=json.loads(manifest.read_text(encoding='utf-8'))
source=index.read_bytes()
assert sha256(source).hexdigest()==release['index_sha256']
assert source.count(b'</body>')==1 and b'id="aesoap-room-entry"' not in source
assert release['editorial_motion_revision']=='one-shot-entrances'
plate=site/'media/home-reading-plate-r7.webp'
assert sha256(plate.read_bytes()).hexdigest()==release['homepage_plate_sha256']
depth=here/'study-depth.png'
assert depth.stat().st_size<100_000 and depth.read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
destination=site/'reading-room'
destination.mkdir(exist_ok=True)
for name in ('index.html','room.css','room.js','study-depth.png'):
    copy2(here/name,destination/name)
entry=(here/'home-entry.html').read_bytes()
result=source.replace(b'</body>',entry+b'</body>')
index.write_bytes(result)
release.update(index_sha256=sha256(result).hexdigest(),immersive_room_revision='director-shot-01-original-plate',
               immersive_room_depth_sha256=sha256(depth.read_bytes()).hexdigest())
manifest.write_text(json.dumps(release,indent=2)+'\n',encoding='utf-8')
