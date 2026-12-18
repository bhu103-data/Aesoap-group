from pathlib import Path
import hashlib
import json

site = Path("site")
p = site / "index.html"
r = site / "release.json"
manifest = json.loads(Path("aesoap-release.json").read_text(encoding="utf-8"))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# Editorial Atelier: original artwork, typography and chapter index only.
atelier = Path('styles/editorial-atelier.html').read_text(encoding='utf-8')
s = p.read_text(encoding='utf-8')
m = json.loads(r.read_text(encoding='utf-8'))
assert sha(p) == m['index_sha256']
assert s.count('</body>') == 1 and 'id="editorial-atelier"' not in s
p.write_text(s.replace('</body>', atelier + '</body>'), encoding='utf-8')
assert sha(site/m['film']) == m['film_sha256']
assert sha(site/manifest['caption']) == manifest['caption_sha256']
m.update(index_sha256=sha(p), editorial_atelier_revision='chapter-index-v1')
r.write_text(json.dumps(m, indent=2) + '\n', encoding='utf-8')
