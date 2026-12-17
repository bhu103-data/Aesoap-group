"""Export the tested room as a self-contained HTML file for offline playback."""
from base64 import b64encode
from pathlib import Path
import re
import sys

destination=Path(sys.argv[1])
root=Path('site/reading-room').resolve()
media=root.parent/'media'
def embed(source):
    path=(root/source).resolve()
    assert path.parent==media and path.suffix=='.webp',source
    return 'data:image/webp;base64,'+b64encode(path.read_bytes()).decode('ascii')

html=(root/'index.html').read_text(encoding='utf-8')
css=(root/'room.css').read_text(encoding='utf-8')
css=re.sub(r'url\("([^"]+\.webp)"\)',lambda m:'url("'+embed(m[1])+'")',css)
js=(root/'room.js').read_text(encoding='utf-8')
assert '</script>' not in js and '</style>' not in css
html=html.replace('<link rel="stylesheet" href="room.css">','<style>'+css+'</style>')
html=html.replace('<script src="room.js" defer></script>','')
html=html.replace('</body>','<script>'+js+'</script></body>')
html=re.sub(r'src="([^"]+\.webp)"',lambda m:'src="'+embed(m[1])+'"',html)
html=html.replace('href="../index.html','href="https://bhu103-data.github.io/Aesoap-group/')
assert 'src="../' not in html and 'url("../' not in html
destination.write_text(html,encoding='utf-8')
