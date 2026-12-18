"""Export a standalone Shot 01 interaction preview without publishing the site."""
from base64 import b64encode
from pathlib import Path
import sys


def data(path):
    return 'data:image/webp;base64,' + b64encode(path.read_bytes()).decode('ascii')


destination = Path(sys.argv[1])
root = Path('site/reading-room').resolve()
html = (root / 'index.html').read_text(encoding='utf-8')
css = (root / 'room.css').read_text(encoding='utf-8')
js = (root / 'room.js').read_text(encoding='utf-8')
assert '</script>' not in js and '</style>' not in css
html = html.replace('<link rel="stylesheet" href="room.css">', '<style>' + css + '</style>')
html = html.replace('<script src="room.js" defer></script>', '')
html = html.replace('</body>', '<script>' + js + '</script></body>')
for path in ['../media/home-reading-plate-r7.webp', 'wings/near.webp', 'wings/far.webp',
             'wings/body.webp', 'wings/rest.webp']:
    assert html.count('"' + path + '"') == 1
    html = html.replace('"' + path + '"', '"' + data(root / path) + '"')
html = html.replace('href="../index.html', 'href="https://bhu103-data.github.io/Aesoap-group/')
destination.write_bytes(html.encode('utf-8'))
