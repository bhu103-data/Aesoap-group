"""Integrate Shot 01 in the homepage and keep the prior butterfly study at its own URL."""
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

# Use the same lens and book geometry as the standalone
# experiment. Only the renderer and the OFL typefaces are shared. The full-page
# scroll handler and external image URL must never run inside the catalogue.
study = Path('prototypes/reading-room-entrance.html').read_text(encoding='utf-8')
engine = study.split('<script>\n', 1)[1].split("\n(()=>{\n  'use strict';", 1)[0]
assert engine.count('function createAisle(') == 1 and 'window.' not in engine
assert 'document.' not in engine and '</script>' not in engine
styles = study.split('<style>',1)[1].split(':root{',1)[0].strip()
assert styles.count('data:font/woff;base64,') == 3
styles = styles.replace('font-family:Reading;', 'font-family:AesoapReading;')
styles = styles.replace('font-family:Library;', 'font-family:AesoapSans;')
notice = study[study.rindex('<!--'):study.rindex('-->') + 3]
assert 'SIL OPEN FONT LICENSE' in notice
controls = (here / 'home-camera.js').read_text(encoding='utf-8')
assert '</script>' not in controls and 'window.scrollTo(0,0)' not in controls
entry = (here / 'home-entry.html').read_text(encoding='utf-8')
entry = (notice + '\n<style id="reading-room-type">' + styles + '</style>\n' + entry
         + '<script id="reading-room-camera">\n(() => {\n"use strict";\n'
         + engine + '\n' + controls + '\n})();\n</script>\n').encode('utf-8')
assert b'room-home-template' in entry and b'<iframe' not in entry
case = (here / 'case-study.html').read_bytes()
assert case.count(b'id="study-book"') == 1 and b'</body>' not in case
meta = """<meta name="description" content="Explore a $49 hand wash through five historical prices, a short film and an interactive reading room. A student case study by Beier Hu and Minji Jung.">
<meta property="og:type" content="website">
<meta property="og:title" content="Aesoap — What makes a hand wash worth $49?">
<meta property="og:description" content="Try the $49 comparison and step inside the reading room. An independent student project by Beier Hu and Minji Jung.">
<meta property="og:image" content="https://bhu103-data.github.io/Aesoap-group/media/home-reading-plate-r7.webp">
<meta property="og:image:alt" content="A reader, a stack of books and an amber Aesoap bottle in a sunlit library.">
<meta name="twitter:card" content="summary_large_image">
""".encode('utf-8')
assert source.count(b'</title>') == 1
result = source.replace(b'</title>', b'</title>' + meta)
result = result.replace(b'</body>', entry + case + b'</body>')
index.write_bytes(result)
release.update(index_sha256=sha256(result).hexdigest(),
               immersive_room_revision='shot-01-desktop-home',
               portfolio_revision='case-study-units-and-tour-v2',
               immersive_room_art_sha256={k: sha256(v).hexdigest() for k, v in art.images.items()})
manifest.write_text(json.dumps(release, indent=2) + '\n', encoding='utf-8')
