"""Assemble the reading room with the original plate and existing butterfly artwork."""
from base64 import b64decode
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
from shutil import copy2


class Butterfly(HTMLParser):
    """Read only the four images from the existing flight and resting groups."""

    def __init__(self):
        super().__init__()
        self.images = {}
        self.flight = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        role = attr.get('class')
        if tag == 'g' and role == 'bf-flight':
            self.flight = True
        if tag != 'image' or not (self.flight or role == 'bf-rest'):
            return
        name = {'bf-near': 'near', 'bf-far': 'far', 'bf-rest': 'rest', None: 'body'}[role]
        prefix = 'data:image/webp;base64,'
        href = attr['href']
        assert href.startswith(prefix) and name not in self.images
        raw = b64decode(href[len(prefix):], validate=True)
        assert raw[:4] == b'RIFF' and raw[8:12] == b'WEBP'
        self.images[name] = raw

    def handle_endtag(self, tag):
        if tag == 'g':
            self.flight = False


here = Path('experiences/reading-room')
site = Path('site')
index = site / 'index.html'
manifest = site / 'release.json'
release = json.loads(manifest.read_text(encoding='utf-8'))
source = index.read_bytes()
assert sha256(source).hexdigest() == release['index_sha256']
assert source.count(b'</body>') == 1 and b'id="aesoap-room-entry"' not in source
assert release['editorial_motion_revision'] == 'one-shot-entrances'
plate = site / 'media/home-reading-plate-r7.webp'
assert sha256(plate.read_bytes()).hexdigest() == release['homepage_plate_sha256']

art = Butterfly()
art.feed(Path('prototypes/dynamic-homepage.html').read_text(encoding='utf-8'))
art.close()
assert set(art.images) == {'near', 'far', 'body', 'rest'}
destination = site / 'reading-room'
wings = destination / 'wings'
wings.mkdir(parents=True, exist_ok=True)
for name, data in art.images.items():
    (wings / f'{name}.webp').write_bytes(data)
for name in ('index.html', 'room.css', 'room.js'):
    copy2(here / name, destination / name)

entry = (here / 'home-entry.html').read_bytes()
result = source.replace(b'</body>', entry + b'</body>')
index.write_bytes(result)
release.update(index_sha256=sha256(result).hexdigest(),
               immersive_room_revision='shot-01-butterfly-guide',
               immersive_room_art_sha256={k: sha256(v).hexdigest() for k, v in art.images.items()})
manifest.write_text(json.dumps(release, indent=2) + '\n', encoding='utf-8')
