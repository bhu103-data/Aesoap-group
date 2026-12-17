"""Assemble the optional Aesoap camera journey without replacing original media."""
from hashlib import sha256
from pathlib import Path
from shutil import copy2
import json

here = Path('experiences/reading-room')
site = Path('site')
index = site/'index.html'
manifest = site/'release.json'
release = json.loads(manifest.read_text(encoding='utf-8'))
source = index.read_bytes()
assert sha256(source).hexdigest() == release['index_sha256']
assert source.count(b'</body>') == 1 and b'id="aesoap-room-entry"' not in source
assert release['editorial_motion_revision'] == 'one-shot-entrances'
photo = here/'jiangnan-study.webp'
assert photo.read_bytes().startswith(b'RIFF') and photo.read_bytes()[8:12] == b'WEBP'
assert photo.stat().st_size < 450_000
destination = site/'reading-room'
destination.mkdir(exist_ok=True)
for name in ('index.html','room.css','room.js'):
    copy2(here/name,destination/name)
new_asset = site/'media'/'jiangnan-study.webp'
assert not new_asset.exists()
copy2(photo,new_asset)
entry=(here/'home-entry.html').read_bytes()
result=source.replace(b'</body>',entry+b'</body>')
index.write_bytes(result)
release.update(index_sha256=sha256(result).hexdigest(),immersive_room_revision='first-person-study-v1',
               immersive_room_asset_sha256=sha256(new_asset.read_bytes()).hexdigest())
manifest.write_text(json.dumps(release,indent=2)+'\n',encoding='utf-8')
