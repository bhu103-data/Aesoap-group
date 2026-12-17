"""Export the reviewed director shot as a self-contained, local HTML preview."""
from base64 import b64encode
from pathlib import Path
import sys

destination=Path(sys.argv[1])
root=Path('site/reading-room').resolve()
def data(path,mime):
    return f'data:{mime};base64,'+b64encode(path.read_bytes()).decode('ascii')
html=(root/'index.html').read_text(encoding='utf-8')
css=(root/'room.css').read_text(encoding='utf-8')
js=(root/'room.js').read_text(encoding='utf-8')
assert '</script>' not in js and '</style>' not in css
html=html.replace('<link rel="stylesheet" href="room.css">','<style>'+css+'</style>')
html=html.replace('<script src="room.js" defer></script>','')
depth=data(root/'study-depth.png','image/png')
html=html.replace('</body>',f'<script>window.AESOAP_DEPTH_IMAGE="{depth}";\n'+js+'</script></body>')
plate=data(root.parent/'media/home-reading-plate-r7.webp','image/webp')
assert html.count('src="../media/home-reading-plate-r7.webp"')==1
html=html.replace('src="../media/home-reading-plate-r7.webp"',f'src="{plate}"')
html=html.replace('href="../index.html','href="https://bhu103-data.github.io/Aesoap-group/')
destination.write_text(html,encoding='utf-8')
