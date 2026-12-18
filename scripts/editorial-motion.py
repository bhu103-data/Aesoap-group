"""Build motion as a progressively enhanced layer over the approved artwork."""
from hashlib import sha256
import json
from pathlib import Path

site = Path("site")
index = site / "index.html"
manifest = site / "release.json"
release = json.loads(manifest.read_text(encoding="utf-8"))
source = index.read_bytes()
fragment = Path("styles/editorial-motion.html").read_bytes()
assert release["editorial_directed_revision"] == "guided-edition-v3"
assert sha256(source).hexdigest() == release["index_sha256"]
assert source.count(b"</body>") == 1 and b'id="editorial-motion"' not in source
result = source.replace(b"</body>",fragment+b"</body>")
index.write_bytes(result)
release.update(index_sha256=sha256(result).hexdigest(),editorial_motion_revision="one-shot-entrances")
manifest.write_text(json.dumps(release,indent=2)+"\n",encoding="utf-8")
