"""Polish the complete folio and stop legacy images competing with its hero."""
from hashlib import sha256
import json
from pathlib import Path
import re

site = Path("site")
index = site / "index.html"
release = site / "release.json"
manifest = json.loads(Path("aesoap-release.json").read_text(encoding="utf-8"))
data = json.loads(release.read_text(encoding="utf-8"))

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

assert data["editorial_atelier_revision"] == "chapter-index-v1"
assert digest(index) == data["index_sha256"]
s = index.read_text(encoding="utf-8")

# These two static images belong to the hidden legacy introduction. Set
# scheduling in markup so the browser's speculative scanner can see it.
def defer_legacy(match):
    return match[0].replace('fetchpriority="high"', 'loading="lazy" decoding="async"')

prior = s.count('fetchpriority="high"')
s, count = re.subn(r'<img[^>]+(?:retailer-v7-5\.jpg|68ef01fa788f808569ae\.jpg)[^>]+>', lambda m: defer_legacy(m) if 'fetchpriority="high"' in m[0] else m[0], s)
assert count >= 2 and s.count('fetchpriority="high"') == prior - 2
assert 'as="image" href="media/home-reading-plate-r7.webp" fetchpriority="high"' in s

# The preserved original photo in the web-scene factory is also offscreen
# during entry. Assign scheduling before src; never swap a source.
old = "const e=el('img','vd-art');e.src=node.src;"
assert s.count(old) == 1
s = s.replace(old, "const e=el('img','vd-art');e.loading='lazy';e.decoding='async';e.src=node.src;")

# Presentation-stage layers live in the second opening and the conclusion.
# Defer them without touching the homepage's independently preloaded plate.
old = "const pic=(file,cls)=>{const im=document.createElement('img');im.src='media/'+file;"
assert s.count(old) == 1
s = s.replace(old, old.replace("im.src=", "im.loading='lazy';im.src="))

# The content is a long single-page folio. Provide a return path without
# replacing any of the inherited proposal copy or presentation controls.
old = '<footer class="footer">'
assert s.count(old) == 1
footer_nav = ('<nav class="folio-footer-nav" aria-label="Return to the folio">'
              '<a href="#ac-home">Back to top</a><a href="#aesoap-chapters">Chapter index</a>'
              '<a href="#wl-7">Campaign proposal</a></nav>')
s = s.replace(old, old + footer_nav)
fragment = Path("styles/editorial-sitewide.html").read_text(encoding="utf-8")
assert s.count("</body>") == 1 and 'id="editorial-sitewide"' not in s
index.write_text(s.replace("</body>", fragment + "</body>"), encoding="utf-8")

assert digest(site / data["film"]) == data["film_sha256"]
assert digest(site / manifest["caption"]) == manifest["caption_sha256"]
data.update(index_sha256=digest(index), editorial_sitewide_revision="folio-contrast-navigation-media-v2")
release.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
