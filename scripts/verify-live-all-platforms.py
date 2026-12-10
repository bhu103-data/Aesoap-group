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
            if m.get('campaign_source_revision')=='pdf-native-three-images-verified':
                originals={'campaign-shanghai.jpeg':'c477dcdd708d59cb894245c594958bd7de47e11dac99a20267f55e005539849b','campaign-sisterhood.jpeg':'c492b5c05a23442a9b5a2fac4c1b9edf8f3dc68f3a0c6b26093bc29273506eb0','campaign-malaysia.jpeg':'c673675a54ec593832eb223da400045f26be09a3672f58b5664585d406b7c3aa'}
                for agent,ua in UA.items():
                    for filename,digest_expected in originals.items():
                        assert sha(fetch('media/'+filename,ua))==digest_expected,(agent,filename,'campaign byte parity')
                print('All six platform UA responses match all three native Campaign assets',flush=True)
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
        profiles=[('mac-webkit-1440',pw.webkit,{},1440,900),('mac-webkit-1280',pw.webkit,{},1280,800),('mac-webkit-retina-1512',pw.webkit,{},1512,982),('mac-webkit-retina-1728',pw.webkit,{},1728,1117),('mac-webkit-2048',pw.webkit,{},2048,1152),('mac-webkit-2560',pw.webkit,{},2560,1440),('mac-webkit-3440',pw.webkit,{},3440,1440),('mac-chrome-retina',pw.chromium,{'channel':'chrome'},1440,900)]
    elif mode=='windows':
        profiles=[('windows-chrome',pw.chromium,{'channel':'chrome'},1440,900)]
    else:
        profiles=[('ipad-webkit',pw.webkit,{},768,1024),('ipad-landscape-webkit',pw.webkit,{},1024,768),('iphone-se-webkit',pw.webkit,{},375,667),('iphone-webkit',pw.webkit,{},390,844),('iphone-large-webkit',pw.webkit,{},430,932),('iphone-landscape-webkit',pw.webkit,{},844,390),('android-chromium',pw.chromium,{},412,915)]
    for name,engine,launch,w,h in profiles:
        browser=engine.launch(**launch)
        options={'viewport':{'width':w,'height':h}}
        if mode=='mac' and 'retina' in name:options.update(device_scale_factor=2)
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
            # Image proportions must also be verified on the exact public release.
            # Run on each platform and entry path, including refresh and legacy URLs.
            # Older releases are audited without retroactively failing their legacy CSS.
            page.evaluate("()=>{for(const i of document.images){if(i.getClientRects().length)i.loading='eager'}}")
            page.wait_for_function("()=>[...document.images].filter(i=>i.getClientRects().length&&i.clientWidth>0&&i.clientHeight>0&&getComputedStyle(i).visibility!=='hidden').every(i=>i.complete)",timeout=30000)
            image_geometry=page.evaluate("""()=>[...document.images].filter(i=>{const s=getComputedStyle(i);return i.getClientRects().length&&i.clientWidth>0&&i.clientHeight>0&&s.visibility!=='hidden'}).map(i=>{const s=getComputedStyle(i),px=v=>parseFloat(v)||0,w=i.clientWidth-px(s.paddingLeft)-px(s.paddingRight),h=i.clientHeight-px(s.paddingTop)-px(s.paddingBottom),nw=i.naturalWidth,nh=i.naturalHeight,f=s.objectFit,err=nw&&nh&&w>0&&h>0?Math.abs((w/h)/(nw/nh)-1):null;return {source:(i.currentSrc||i.src).startsWith('data:')?'inline':i.currentSrc||i.src,native:[nw,nh],content:[w,h],fit:f,decoded:i.complete&&nw>0&&nh>0,boxRatioError:err,transform:s.transform}})""")
            issues=[v for v in image_geometry if not v['decoded'] or min(v['content'])<=0 or (v['fit']=='fill' and (v['boxRatioError'] is None or v['boxRatioError']>.02))]
            svg_none=page.evaluate("()=>[...document.querySelectorAll('svg image[preserveAspectRatio]')].filter(i=>i.getClientRects().length&&i.getAttribute('preserveAspectRatio').trim().split(/\\s+/)[0]==='none').map(i=>({source:i.getAttribute('href')||i.getAttribute('xlink:href'),width:i.getAttribute('width'),height:i.getAttribute('height')}))")
            record={'profile':name,'state':state,'index_sha256':expected,'html_images':image_geometry,'distortion_or_decode_issues':issues,'svg_explicit_nonproportional_scaling_review':svg_none,'r53_live_image_geometry':True}
            (out/f'{name}-{state}-image-proportions.json').write_text(json.dumps(record,indent=2))
            print('Live image proportions:',name,state,'images',len(image_geometry),'issues',len(issues),'SVG review',len(svg_none),flush=True)
            if m.get('image_proportion_revision'):
                assert len(image_geometry)>10,(name,state,'image audit unexpectedly empty')
                assert not issues,(name,state,issues)
            page.screenshot(path=str(out/f'{name}-{state}.png'),timeout=30000)

            # Validate the actual approved white gallery, not merely the HTML hash.
            if m.get('campaign_presentation_revision') in ('r51-penultimate-three-original-images-white-style','r54-aligned-native-proportion-media-mounts'):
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
                    assert c['native'][0]>0 and c['native'][1]>0 and c['image'][1]>0 and (w<700 or c['image'][0]>=(c['bounds'][2]-c['bounds'][0])*.89),(name,state,c)
                    assert c['fit']=='contain' and len(c['text'])>25,(name,state,c)
                    if m.get('campaign_presentation_revision')=='r51-penultimate-three-original-images-white-style' or w<700:
                        assert abs((c['image'][0]/c['image'][1])/(c['native'][0]/c['native'][1])-1)<.035,(name,state,c)
                    if m.get('campaign_source_revision')=='pdf-native-three-images-verified':
                        files={'e5c4bf2ca0d38e655dd8.jpg':([990,1265],'c477dcdd708d59cb894245c594958bd7de47e11dac99a20267f55e005539849b'),'3be01d9f591d4bb2ef14.jpg':([2048,1150],'c492b5c05a23442a9b5a2fac4c1b9edf8f3dc68f3a0c6b26093bc29273506eb0'),'be411f914dcb6084a72a.jpg':([411,735],'c673675a54ec593832eb223da400045f26be09a3672f58b5664585d406b7c3aa')}
                        files.update({'campaign-shanghai.jpeg':files['e5c4bf2ca0d38e655dd8.jpg'],'campaign-sisterhood.jpeg':files['3be01d9f591d4bb2ef14.jpg'],'campaign-malaysia.jpeg':files['be411f914dcb6084a72a.jpg']})
                        key=c['source'].split('/')[-1];assert key in files and c['native']==files[key][0],(name,state,c)
                        assert sha(fetch(c['source'],UA['mac-safari'] if mode=='mac' else UA['windows']))==files[key][1],(name,state,key,'original HTTP hash')
                if w>=700:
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
            # R58+ exact-release gallery interaction checks. Exercise real touch
            # on mobile contexts and keyboard plus pointer on desktop; preserve
            # original source bytes and record each result against the pinned SHA.
            if m.get('campaign_detail_revision'):
                dialog=page.locator('#r58-campaign-detail')
                page.wait_for_function("()=>document.querySelectorAll('#web-story .r58-photo-detail').length===6")
                details=[]
                touch=bool(options.get('has_touch'))
                for section in ('wl-4','wl-7'):
                    gallery=page.locator('#'+section+' .r21-panel-gallery')
                    assert gallery.locator('.r58-photo-detail').count()==3,(name,state,section)
                    for index,figure in enumerate(gallery.locator('.r21-panel').all()):
                        button=figure.locator('.r58-photo-detail')
                        image=figure.locator('img')
                        image.evaluate("i=>{i.loading='eager';return i.decode()}")
                        original=image.evaluate("i=>({src:i.currentSrc||i.src,width:i.naturalWidth,height:i.naturalHeight})")
                        if touch:button.tap()
                        else:button.click()
                        assert dialog.is_visible(),(name,state,section,index,'detail not open')
                        actual=dialog.locator('img').evaluate("i=>i.decode().then(()=>({src:i.currentSrc||i.src,width:i.naturalWidth,height:i.naturalHeight,fit:getComputedStyle(i).objectFit}))")
                        assert actual['fit']=='contain' and all(actual[k]==original[k] for k in original),(name,state,section,index,original,actual)
                        assert dialog.evaluate("d=>{const r=d.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1&&r.bottom<=innerHeight+1}"),(name,state,section,index,'dialog overflow')
                        if index==0:page.screenshot(path=str(out/f'{name}-{state}-{section}-original-detail.png'),timeout=30000)
                        close=dialog.locator('button')
                        if touch:close.tap()
                        else:close.click()
                        assert not dialog.is_visible()
                        button.evaluate("b=>new Promise((resolve,reject)=>{let n=0;function check(){if(document.activeElement===b)return resolve(true);if(++n>60)return reject(Error('focus not restored'));requestAnimationFrame(check)}check()})")
                        if not touch:
                            button.press('Enter')
                            assert dialog.is_visible()
                            page.keyboard.press('Escape')
                            assert not dialog.is_visible()
                            button.evaluate("b=>new Promise((resolve,reject)=>{let n=0;function check(){if(document.activeElement===b)return resolve(true);if(++n>60)return reject(Error('focus not restored'));requestAnimationFrame(check)}check()})")
                        assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
                        details.append({'section':section,'index':index,'original':original,'input':'touch' if touch else 'pointer+keyboard','passed':True})
                assert len(details)==6
                (out/f'{name}-{state}-campaign-detail.json').write_text(json.dumps({'profile':name,'state':state,'index_sha256':expected,'details':details},indent=2))
                print('Exact release original photo interaction:',name,state,len(details),flush=True)
            page.evaluate("()=>window.scrollTo({top:0,behavior:'instant'})")

        if mode=='mac':
            screen=page.evaluate("()=>({width:innerWidth,height:innerHeight,dpr:devicePixelRatio,scrollWidth:document.documentElement.scrollWidth})")
            assert screen['dpr']==(2 if 'retina' in name else 1),(name,screen)
            assert screen['scrollWidth']<=screen['width']+2,(name,screen)
            print('Mac Retina / window evidence:',name,screen,flush=True)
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
        results.append({'profile':name,'os':platform.platform(),'arch':platform.machine(),'browser':browser.version,'revision':rev,'index_sha256':expected,'fresh_refresh_legacy_cart':'passed','actual_mac_os':platform.system()=='Darwin','native_safari_app':False,'physical_mobile':False,'device_pixel_ratio':2 if mode=='mac' and 'retina' in name else options.get('device_scale_factor',1)})
        ctx.close();browser.close()
(out/f'{mode}.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
