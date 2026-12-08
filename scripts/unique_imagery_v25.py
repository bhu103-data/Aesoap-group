from pathlib import Path
import sys, urllib.request, io, re
from PIL import Image
p=Path(sys.argv[1])/'index.html';s=p.read_text();media=p.parent/'media'
assert 'atelier-realization-v24' in s and s.count('media/price-paradox-v20.mp4')==3
sources={
 'v25-access.jpg':'https://images.unsplash.com/photo-1764728671460-34931d8261f5?auto=format&fit=max&w=1400&q=82',
 'v25-reading.jpg':'https://images.unsplash.com/photo-1776618917402-4721be61dce0?auto=format&fit=max&w=1400&q=82'
}
for filename,url in sources.items():
 dest=media/filename
 if not dest.exists():
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35) as response:
   im=Image.open(io.BytesIO(response.read())).convert('RGB')
   assert min(im.size)>=900
   im.thumbnail((1600,1600));im.save(dest,quality=86,optimize=True)
 with Image.open(dest) as im:im.verify()
# Product-detail uses the alternate supplied concept, not the comparison photograph.
old="const real=new Image();real.onload=()=>{photo.src=real.src;credit.textContent='Retailer product photograph · experience and identity are hypotheses';art.classList.add('v9-real-product')};real.src=source('#compare .product-card.featured img').src;"
assert s.count(old)==1
s=s.replace(old,"photo.alt='Supplied concept product photograph for the detail study';credit.textContent='Concept product image · Experience and identity are hypotheses.';",1)
old="const f=figure(product,'Retailer product photograph');"
assert s.count(old)==1
s=s.replace(old,"const f=figure('68ef01fa788f808569ae.jpg','Concept still of an amber bottle beside a faucet · Illustration, not customer evidence');",1)
old="const swaps=[['wl-6','be411f914dcb6084a72a.jpg','Malaysia · Existing campaign, context for the proposal'],['wl-10','e5c4bf2ca0d38e655dd8.jpg','Shanghai · Existing Women’s Library campaign']];"
assert s.count(old)==1
s=s.replace(old,"const swaps=[['wl-6','v25-access.jpg','Library aisle · Photo by Jason Leung / Unsplash · Context for the proposal'],['wl-10','v25-reading.jpg','Open book at sunset · Photo by Tícia Vesztergombi / Unsplash · Illustrative']];",1)
old="[[creative,'Campaign creative · Proposed metrics, not actual results']]"
assert s.count(old)==1
s=s.replace(old,"[['v25-measurement.svg','Proposed measurement framework · Not actual results']]",1)
# Unique original editorial illustration; does not imply measured results.
svg="""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="960" viewBox="0 0 1200 960" role="img" aria-label="Proposed campaign measurement framework: engagement, reading, participation, feedback"><rect width="1200" height="960" fill="#e4d7bf"/><path d="M60 80H1140M60 880H1140M600 210V745M125 480H1075" stroke="#a29075" stroke-width="2" fill="none"/><text x="100" y="156" font-family="Georgia,serif" font-size="52" fill="#372d21">Ways to listen.</text><g fill="none" stroke="#755d42" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M200 290h120v84H200z M225 374l-13 26 39-26 M230 325h60"/><path d="M760 290q57-28 115 0v105q-58-24-115 0zm0 0q-57-28-115 0v105q58-24 115 0"/><path d="M205 625h145v95H205z M235 625v-30h85v30 M246 659h61"/><path d="M670 620h160v100H670z M700 670l19 18 34-41 M780 658h25 M780 690h25"/></g><g font-family="Georgia,serif" font-size="32" fill="#332b20"><text x="200" y="444">Engagement</text><text x="645" y="444">Reading</text><text x="200" y="780">Participation</text><text x="645" y="780">Feedback</text></g><text x="100" y="852" font-family="Arial,sans-serif" font-size="19" letter-spacing="4" fill="#665541">PROPOSED MEASURES  /  NO RESULTS CLAIMED</text></svg>"""
(media/'v25-measurement.svg').write_text(svg)
s=s.replace('</body>',"""<style id="unique-imagery-v25">#web-story #wl-6 .visual-gallery img,#web-story #wl-10 .visual-gallery img{object-fit:contain;background:#ded2bc}#web-story #wl-9 .visual-gallery img{object-fit:contain;background:#e4d7bf}#web-story .vd-detail-art:not(.v9-real-product) .vd-art{object-fit:contain}#web-story #reviews .visual-review-layout>figure img{mix-blend-mode:normal}#web-story .unique-photo-credit{font:11px/1.4 Arial,sans-serif;color:inherit;text-decoration:underline;text-underline-offset:3px}</style><script id="unique-imagery-behavior-v25">(()=>{function init(){if(!document.body.classList.contains('atelier-realized'))return false;const links=[['wl-6','https://unsplash.com/photos/a-library-aisle-with-bookshelves-and-sunlight-through-window-xmeRBPunJR8'],['wl-10','https://unsplash.com/photos/an-open-book-with-pages-fanned-out-in-sunlight-5Ctv2_iQik0']];for(const [id,url] of links){const cap=document.querySelector('#'+id+' .visual-gallery figcaption');if(cap){const a=document.createElement('a');a.href=url;a.target='_blank';a.rel='noopener noreferrer';a.className='unique-photo-credit';a.textContent=cap.textContent;cap.replaceChildren(a)}}document.body.classList.add('unique-imagery');return true}if(!init()){const ob=new MutationObserver(()=>{if(init())ob.disconnect()});ob.observe(document.body,{attributes:true,attributeFilter:['class']})}})();</script></body>""",1)
p.write_text(s)
print('V25: two newly licensed photographs, one original measurement illustration and two unused product concept photographs; duplicate visual sources replaced')
