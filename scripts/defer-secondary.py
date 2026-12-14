"""Defer secondary catalogue media without deferring the hero or film."""
import hashlib
import json
import re
from pathlib import Path

root = Path("site")
page = root / "index.html"
manifest = root / "release.json"
data = json.loads(manifest.read_bytes())
source = page.read_bytes()
if hashlib.sha256(source).hexdigest() != data["index_sha256"]:
    raise SystemExit("Stale index checksum before image scheduling")

def schedule(match):
    tag = match[0]
    if any(key in tag for key in (b"loading=", b"fetchpriority=", b"butterfly", b"hero", b"ac-bf-")):
        return tag
    if b"media/" not in tag:
        return tag
    attrs = b" loading=lazy"
    if b"decoding=" not in tag:
        attrs += b" decoding=async"
    return tag[:4] + attrs + tag[4:]

result = re.sub(rb"<img\s[^<>]*>", schedule, source)
print("Deferred images:", result.count(b"loading=lazy") - source.count(b"loading=lazy"))
if b'id="amber-launcher"' not in result:
    assert result.count(b'</body>') == 1
    result = result.replace(b'</body>', Path('styles/amber-launcher.html').read_bytes() + b'</body>')
(root/'media'/'amber-view.html').write_bytes(Path('styles/amber-view.html').read_bytes())
if result != source:
    data["index_sha256"] = hashlib.sha256(result).hexdigest()
    page.with_suffix(".tmp").write_bytes(result)
    page.with_suffix(".tmp").replace(page)
    manifest.with_suffix(".tmp").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    manifest.with_suffix(".tmp").replace(manifest)
