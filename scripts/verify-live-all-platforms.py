"""Check one exact public release across real desktop operating systems.
Never count a UA string or Playwright WebKit alone as native Safari."""
import hashlib,json,os,platform,re,sys,time
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urljoin
BASE='https://bhu103-data.github.io/Aesoap-group/'
def fetch(path,ua):
    req=Request(urljoin(BASE,path),headers={'User-Agent':ua,'Accept-Encoding':'identity','Cache-Control':'no-cache','Pragma':'no-cache'})
    with urlopen(req,timeout=30) as r:return r.read()
sha=lambda b:hashlib.sha256(b).hexdigest()
UA={
 'mac-safari':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15',
 'mac-chrome':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
 'windows':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
 'ipad':'Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1',
 'iphone':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1',
 'android':'Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36'
}
def snapshot(expected=''):
    required=os.environ.get('REQUIRED_ENTRY_REVISION','').strip()
    attempts=16 if required or expected else 4
    for attempt in range(attempts):
        try:
            nonce=str(time.time_ns())
            m=json.loads(fetch('release.json?sync='+nonce,UA['mac-safari']))
            digest=m['index_sha256']
            assert not required or m['entry_revision']==required,('waiting for required release',required,m['entry_revision'])
            assert not expected or expected==digest,(expected,digest)
            for name,ua in UA.items():
                for path in ('','?sync='+nonce):
                    html=fetch(path,ua)
                    assert sha(html)==digest,(name,path,sha(html),digest)
                    assert m['film'].encode() in html,(name,'film reference missing')
                    marker=re.search(rb'<meta name="aesoap-home-revision" content="([^"]+)"',html)
                    assert marker and marker.group(1).decode()==m['entry_revision'],name
            return m
        except Exception as exc:
            print('Snapshot not yet coherent:',repr(exc),flush=True)
            if attempt==attempts-1:raise
            time.sleep(15)
mode=sys.argv[1]
out=Path('platform-evidence');out.mkdir(exist_ok=True)
expected=os.environ.get('EXPECTED_INDEX_SHA','').strip()
if mode=='snapshot':
    m=snapshot(expected)
    Path('platform-evidence/manifest.json').write_text(json.dumps(m,indent=2))
    with open(os.environ['GITHUB_OUTPUT'],'a') as f:f.write('sha='+m['index_sha256']+'\n')
    print('All six public UA responses match',m['entry_revision'],m['index_sha256'])
    sys.exit(0)
assert re.fullmatch('[a-f0-9]{64}',expected),'Expected exact published document hash'
m=snapshot(expected)
rev=m['entry_revision']
if mode=='mac':assert platform.system()=='Darwin'
if mode=='windows':assert platform.system()=='Windows'
from playwright.sync_api import sync_playwright
results=[]
with sync_playwright() as pw:
    if mode=='mac':
        profiles=[('mac-webkit-1440',pw.webkit,{},1440,900),('mac-webkit-1280',pw.webkit,{},1280,800),('mac-chrome',pw.chromium,{'channel':'chrome'},1440,900)]
    elif mode=='windows':
        profiles=[('windows-chrome',pw.chromium,{'channel':'chrome'},1440,900)]
    else:
        profiles=[('ipad-webkit',pw.webkit,{},768,1024),('ipad-landscape-webkit',pw.webkit,{},1024,768),('iphone-se-webkit',pw.webkit,{},375,667),('iphone-webkit',pw.webkit,{},390,844),('iphone-large-webkit',pw.webkit,{},430,932),('iphone-landscape-webkit',pw.webkit,{},844,390),('android-chromium',pw.chromium,{},412,915)]
    for name,engine,launch,w,h in profiles:
        browser=engine.launch(**launch)
        options={'viewport':{'width':w,'height':h}}
        if name.startswith('ipad-'):options.update(is_mobile=True,has_touch=True,device_scale_factor=2,user_agent=UA['ipad'])
        if name.startswith('iphone-'):options.update(is_mobile=True,has_touch=True,device_scale_factor=3,user_agent=UA['iphone'])
        if name=='android-chromium':options.update(is_mobile=True,has_touch=True,user_agent=UA['android'])
        ctx=browser.new_context(**options)
        page=ctx.new_page();errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        for state,url in [('fresh',BASE),('refresh',None),('legacy',BASE+'?release=281-r1&utm_source=platform-sync#intro')]:
            response=page.reload(wait_until='load',timeout=60000) if url is None else page.goto(url,wait_until='load',timeout=60000)
            assert response and response.ok,(name,state)
            actual=sha(response.body())
            if actual!=expected:
                latest=json.loads(fetch('release.json?drift='+str(time.time_ns()),UA['mac-safari']))
                raise AssertionError({'profile':name,'visit':state,'expected':expected,'actual':actual,'current_manifest':latest['index_sha256'],'deployment_changed':latest['index_sha256']!=expected,'response_url':response.url})
            page.wait_for_function("(r)=>document.querySelector('meta[name=aesoap-home-revision]')?.content===r",arg=rev,timeout=30000)
            if state=='legacy':
                page.wait_for_function("(r)=>location.hash==='#ac-home'&&new URLSearchParams(location.search).get('release')===r&&new URLSearchParams(location.search).get('utm_source')==='platform-sync'",arg=rev,timeout=30000)
            if m.get('first_paint_revision'):
                page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'",timeout=30000)
            page.wait_for_function("()=>document.querySelector('.r7-frame .ac-concept-scene')?.naturalWidth>=1600&&document.querySelectorAll('.r22-global-tools .r22-control').length===3",timeout=30000)
            assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2'),(name,state,'horizontal overflow')
            assert page.locator('.r8-motion-toggle').count()==0
            assert page.locator('template[id^=wl-original]').count()==11
            assert page.locator('#r8-bag-dialog').count()==1
            assert page.locator('#parody .vd-film video').count()>=1
            if m.get('classroom_order_revision'):
                assert page.evaluate("()=>!!(document.querySelector('#wl-2').compareDocumentPosition(document.querySelector('#wl-1'))&Node.DOCUMENT_POSITION_FOLLOWING)")
            if m.get('header_composition_revision'):
                assert page.evaluate("""()=>{const h=document.querySelector('body>header').getBoundingClientRect();return [...document.querySelectorAll('body>header nav>a,body>header .r22-control')].every(e=>{const r=e.getBoundingClientRect();return r.height>=43&&r.top>=h.top-1&&r.bottom<=h.bottom+1&&r.left>=-1&&r.right<=innerWidth+1})}"""),(name,state,'header clipping')
            if m.get('persistent_header_revision'):
                assert page.locator('body > header nav').count()==0
                assert page.locator('.r38-chapter-nav a').count()==7
                assert page.evaluate("""()=>{const h=document.querySelector('body>header');const r=h.getBoundingClientRect();return h.dataset.r38SingleRow==='true'&&r.height>=44&&r.height<=77}"""),(name,state,'single row header')
            if m.get('reference_botanical_parity_revision'):
                assert page.locator('#site-opening .v150-bottle').is_visible()
                assert page.locator('#site-opening .v150-set').is_visible()
            if m.get('native_product_scene_revision'):
                p=page.locator('#intro img[src$="native-product-ritual.webp"]')
                assert p.count()==1 and p.is_visible(),(name,state,'missing distinct photo')
                assert p.evaluate("(i)=>i.decode().then(()=>i.naturalWidth===530&&i.naturalHeight===690)")
            page.screenshot(path=str(out/f'{name}-{state}.png'),timeout=30000)

            # Validate the actual approved white gallery, not merely the HTML hash.
            if m.get('campaign_presentation_revision')=='r51-penultimate-three-original-images-white-style':
                campaign=page.locator('#wl-4')
                gallery=campaign.locator('.r21-panel-gallery')
                assert gallery.locator('.r21-panel').count()==3,(name,state,'missing campaign')
                for im in gallery.locator('.r21-panel img').all():
                    im.evaluate("i=>{i.loading='eager';return i.decode()}")
                campaign.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
                campaign_visual_parity=campaign.evaluate("""e=>{const g=e.querySelector('.r21-panel-gallery'),t=e.querySelector('.visual-heading');return {background:getComputedStyle(e).backgroundColor,heading:getComputedStyle(t).color,cards:[...g.querySelectorAll('.r21-panel')].map(c=>{const i=c.querySelector('img'),p=i.getBoundingClientRect(),r=c.getBoundingClientRect();return {background:getComputedStyle(c).backgroundColor,caption:getComputedStyle(c.querySelector('figcaption')).color,source:i.getAttribute('src'),native:[i.naturalWidth,i.naturalHeight],image:[p.width,p.height],bounds:[r.left,r.top,r.right,r.bottom],fit:getComputedStyle(i).objectFit,text:c.textContent.trim()}})}}""")
                assert campaign_visual_parity['background']=='rgb(250, 249, 246)' and campaign_visual_parity['heading']=='rgb(41, 40, 35)',(name,state,campaign_visual_parity)
                cards=campaign_visual_parity['cards']
                for c in cards:
                    assert c['background']=='rgb(255, 255, 255)' and c['caption']=='rgb(41, 40, 35)',(name,state,c)
                    assert c['native'][0]>0 and c['native'][1]>0 and c['image'][1]>0 and c['image'][0]>=(c['bounds'][2]-c['bounds'][0])*.89,(name,state,c)
                    assert c['fit']=='contain' and abs(c['image'][0]/c['image'][1]-c['native'][0]/c['native'][1])<.035 and len(c['text'])>25,(name,state,c)
                if not page.evaluate("()=>matchMedia('(max-width:699px), (hover:none) and (pointer:coarse) and (max-height:500px)').matches"):
                    assert max(c['bounds'][1] for c in cards)-min(c['bounds'][1] for c in cards)<=2,(name,state,cards)
                else:
                    assert all(cards[i]['bounds'][3]<=cards[i+1]['bounds'][1]+1 for i in range(2)),(name,state,cards)
                if state=='fresh': campaign_sources=[c['source'] for c in cards]
                else: assert [c['source'] for c in cards]==campaign_sources,(name,state,'campaign source changed')
                assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2'),(name,state)
                page.screenshot(path=str(out/f'{name}-{state}-three-campaigns.png'),timeout=30000)
                print('White three-campaign parity:',name,state,json.dumps(campaign_visual_parity),flush=True)
            if m.get('voices_palette_revision')=='original-warm-white-all-viewports':
                voices=page.locator('#wl-7')
                assert voices.evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(250, 249, 246)',(name,state,'voices background')
                assert voices.locator('.r21-panel-gallery .r21-panel').count()==3
                assert voices.locator('.r21-panel-gallery .r21-panel').evaluate_all("cards=>cards.every(c=>getComputedStyle(c).backgroundColor==='rgb(255, 255, 255)'&&getComputedStyle(c.querySelector('figcaption')).color==='rgb(41, 40, 35)')"),(name,state,'voices cards')
                voices.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
                page.screenshot(path=str(out/f'{name}-{state}-voices-white.png'),timeout=30000)
            # Inventory every rendered story image, including offscreen lazy assets.
            # Preserve the approved film and intentional photographic cropping.
            images=page.evaluate("""async()=>{const nodes=[...document.querySelectorAll('#web-story img')];
              const visible=nodes.filter(i=>i.getClientRects().length&&i.clientWidth>0&&i.clientHeight>0&&getComputedStyle(i).visibility!=='hidden');
              const rows=await Promise.all(visible.map(async i=>{
                i.loading='eager';try{await i.decode()}catch{}
                const s=getComputedStyle(i),r=i.getBoundingClientRect(),nw=i.naturalWidth,nh=i.naturalHeight;
                const px=v=>parseFloat(v)||0;
                const bw=i.clientWidth-px(s.paddingLeft)-px(s.paddingRight),bh=i.clientHeight-px(s.paddingTop)-px(s.paddingBottom);
                const mismatch=nw&&nh&&bw>0&&bh>0?Math.abs((bw/bh)/(nw/nh)-1):null;
                const editorial=!!i.closest('#wl-4 .r21-panel-gallery,#wl-7 .r21-panel-gallery');
                const fit=s.objectFit,loss=mismatch===null?null:1-Math.min((bw/bh)/(nw/nh),(nw/nh)/(bw/bh));
                return {source:i.currentSrc||i.getAttribute('src'),section:i.closest('section[id]')?.id||i.closest('[id]')?.id||'',alt:i.alt,
                  natural:[nw,nh],box:[bw,bh],screen:[r.width,r.height],fit,editorial,
                  broken:!nw||!nh,distorted:fit==='fill'&&mismatch!==null&&mismatch>.025,
                  cropped:fit==='cover'&&loss!==null&&loss>.025,cropFraction:fit==='cover'?loss:null,
                  editorialCrop:editorial&&((fit==='cover'&&loss!==null&&loss>.025)||(fit==='none'&&(nw>bw+1||nh>bh+1))),
                  upscaled:nw>0&&nh>0&&Math.max(bw/nw,bh/nh)>1.25};
              }));return {total:nodes.length,visible:visible.length,rows};}""")
            (out/f'{name}-{state}-image-proportions.json').write_text(json.dumps(images,indent=2),encoding='utf-8')
            assert images['visible']>0,(name,state,'no story images audited')
            defects=[i for i in images['rows'] if i['broken'] or i['distorted'] or i['editorialCrop']]
            print('Sitewide image audit:',name,state,'visible',images['visible'],'cropped',sum(i['cropped'] for i in images['rows']),'upscaled',sum(i['upscaled'] for i in images['rows']),flush=True)
            assert not defects,(name,state,'broken, stretched or cropped editorial images',defects)
            page.evaluate("()=>window.scrollTo({top:0,behavior:'instant'})")

        page.locator('.r22-global-tools .r22-bag').click()
        assert page.locator('#r8-bag-dialog').is_visible()
        page.screenshot(path=str(out/f'{name}-bag.png'))
        page.locator('#r8-bag-dialog .r8-close').click()
        assert not page.locator('#r8-bag-dialog').is_visible()
        if name.startswith(('iphone-','ipad-')):
            # Touch-capable WebKit, portrait and landscape. Test real hit targets
            # and viewport after opening/closing the shopping dialog.
            page.locator('.r22-global-tools .r22-bag').tap()
            assert page.locator('#r8-bag-dialog').is_visible(),name
            assert page.locator('#r8-bag-dialog').evaluate("""e=>{const r=e.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1&&r.bottom<=innerHeight+1}"""),(name,'dialog outside viewport')
            page.locator('#r8-bag-dialog .r8-close').tap()
            assert not page.locator('#r8-bag-dialog').is_visible(),name
            assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2'),name
            page.screenshot(path=str(out/f'{name}-touch-return.png'))
        assert not errors,(name,errors)
        results.append({'profile':name,'os':platform.platform(),'arch':platform.machine(),'browser':browser.version,'revision':rev,'index_sha256':expected,'fresh_refresh_legacy_cart':'passed','actual_mac_os':platform.system()=='Darwin','native_safari_app':False,'physical_mobile':False})
        ctx.close();browser.close()
(out/f'{mode}.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
