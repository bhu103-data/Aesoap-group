"""Install the award-informed editorial route without changing original media."""
from hashlib import sha256
import json
from pathlib import Path

site = Path("site")
path = site / "index.html"
release = site / "release.json"
data = json.loads(release.read_text(encoding="utf-8"))
manifest = json.loads(Path("aesoap-release.json").read_text(encoding="utf-8"))

def digest(file):
    return sha256(file.read_bytes()).hexdigest()

assert data["editorial_sitewide_revision"] == "folio-contrast-navigation-media-v2"
assert digest(path) == data["index_sha256"]
assert digest(site / data["film"]) == data["film_sha256"]
assert digest(site / manifest["caption"]) == manifest["caption_sha256"]
source = path.read_text(encoding="utf-8")
fragment = Path("styles/editorial-directed.html").read_text(encoding="utf-8")
assert source.count("</body>") == 1 and 'id="editorial-directed"' not in source
path.write_text(source.replace("</body>", fragment + "</body>"), encoding="utf-8")
data.update(index_sha256=digest(path), editorial_directed_revision="guided-edition-v3")
release.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
