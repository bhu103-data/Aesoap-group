"""Verify the actual public Pages response, not just the local build."""
import hashlib, json, os, re, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode, urljoin
BASE='https://bhu103-data.github.io/Aesoap-group/'
UA={
 'desktop':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
 'tablet':'Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1',
 'phone':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'}
def get(path,ua,nonce):
 u=urljoin(BASE,path)+('?' if '?' not in path else '&')+urlencode({'verify':nonce})
 req=Request(u,headers={'User-Agent':ua,'Accept-Encoding':'identity','Cache-Control':'no-cache','Pragma':'no-cache'})
 with urlopen(req,timeout=25) as r:
  return r.read(),r.headers.get('Content-Type'),r.geturl()
sha=lambda v:hashlib.sha256(v).hexdigest()
expected=os.environ.get('EXPECTED_INDEX_SHA','').strip()
assert not expected or re.fullmatch('[a-f0-9]{64}',expected)
out=[]
for attempt in range(4):
 try:
  out=[]
  nonce=str(time.time_ns())
  for device,ua in UA.items():
   manifest,_,manifest_url=get('release.json',ua,nonce)
   m=json.loads(manifest)
   html,content_type,url=get('',ua,nonce)
   actual=sha(html)
   assert actual==m['index_sha256'],(device,actual,m['index_sha256'])
   if expected:assert actual==expected,(device,actual,expected)
   marker=re.search(rb'<meta name="aesoap-home-revision" content="([^"]+)"',html)
   assert marker and marker.group(1).decode()==m['entry_revision']
   # The original resources are referenced by the exact same published document.
   assert 'text/html' in content_type and m['film'].encode() in html
   out.append({'device':device,'entry_revision':m['entry_revision'],'index_sha256':actual,'manifest_sha256':sha(manifest),'response_url':url,'manifest_url':manifest_url})
  assert len({x['index_sha256'] for x in out})==1
  assert len({x['manifest_sha256'] for x in out})==1
  break
 except Exception as e:
  print('Public deployment consistency check:',attempt+1,repr(e),flush=True)
  if attempt==3:raise
  time.sleep(15)
Path('qa-live-three-device.json').write_text(json.dumps({'verification':'public HTTP bytes and manifest; not physical device rendering','expected_index_sha256':expected or None,'devices':out},indent=2)+'\n')
print(Path('qa-live-three-device.json').read_text())
