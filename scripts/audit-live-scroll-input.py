"""Independent exact-live audit; headless lab observations, not field CWV or physical devices."""
import hashlib,json,statistics,time,os,platform
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE='https://bhu103-data.github.io/Aesoap-group/'
VARIANT=os.environ.get('SCROLL_LAB_VARIANT','baseline')
assert VARIANT in ('baseline','candidate')
OUT=Path('scroll-evidence')/VARIANT
OUT.mkdir(parents=True,exist_ok=True)
def digest(body): return hashlib.sha256(body).hexdigest()
INIT="""()=>{
 window.__lab={lcp:[],cls:[],tasks:[],event:[],supported:PerformanceObserver.supportedEntryTypes||[]};
 for(const [type,key] of [['largest-contentful-paint','lcp'],['layout-shift','cls'],['longtask','tasks'],['event','event']]){
  if(!window.__lab.supported.includes(type))continue;
  try{const o=new PerformanceObserver(l=>{for(const e of l.getEntries()){
   if(type==='layout-shift'){if(!e.hadRecentInput)window.__lab.cls.push({t:e.startTime,v:e.value})}
   else if(type==='event'){if(e.interactionId)window.__lab.event.push({t:e.startTime,v:e.duration,id:e.interactionId,name:e.name})}
   else window.__lab[key].push({t:e.startTime,v:type==='largest-contentful-paint'?e.startTime:e.duration})
  }});o.observe({type,buffered:true,...(type==='event'?{durationThreshold:16}:{})})}catch(e){}
 }
}"""
START="""()=>{const r=document.scrollingElement;window.__scrollLab={start:r.scrollTop,previous:null,frames:[],header:[],active:true,events:0};const x=window.__scrollLab;
 x.onScroll=()=>x.events++;window.addEventListener('scroll',x.onScroll,{passive:true});
 function tick(t){if(!x.active)return;if(x.previous!==null)x.frames.push(t-x.previous);x.previous=t;
 const h=document.querySelector('body>header');if(h){const b=h.getBoundingClientRect();x.header.push([b.top,b.height])}
 requestAnimationFrame(tick)}requestAnimationFrame(tick)}"""
STOP="""()=>{const x=window.__scrollLab;x.active=false;window.removeEventListener('scroll',x.onScroll);return {frames:x.frames,header:x.header,events:x.events,distance:document.scrollingElement.scrollTop-x.start}}"""
def percentile(values,p):
    if not values:return None
    s=sorted(values)
    return round(s[int((len(s)-1)*p)],2)
def cls_max(entries):
    best=total=0; start=last=None
    for e in sorted(entries,key=lambda x:x['t']):
        t=e['t']
        if start is None or t-last>1000 or t-start>5000:start=t;total=0
        total+=e['v'];last=t;best=max(best,total)
    return round(best,4)
with sync_playwright() as p:
    request=p.request.new_context(extra_http_headers={'Cache-Control':'no-cache'})
    manifest=request.get(BASE+'release.json?audit='+str(time.time_ns())).json()
    expected=manifest['index_sha256']
    if VARIANT=='candidate':
        prior=json.loads((OUT.parent/'baseline'/'manifest.json').read_text())
        assert prior['index_sha256']==expected,'Baseline and candidate releases differ; no valid A/B comparison'
    patch=Path('styles/scroll-input-lab-candidate.html').read_bytes() if VARIANT=='candidate' else b''
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2))
    results=[];failures=[]
    profiles=[('desktop-chromium',p.chromium,1440,900,False),('tablet-chromium',p.chromium,768,1024,True),('mobile-chromium',p.chromium,390,844,True),('desktop-webkit',p.webkit,1440,900,False),('mobile-webkit',p.webkit,390,844,True)]
    mac=os.environ.get('SCROLL_LAB_PLATFORM')=='mac'
    if mac:
        assert platform.system()=='Darwin'
        profiles=[('mac-retina-webkit-1440',p.webkit,1440,900,False),('mac-retina-webkit-1280',p.webkit,1280,800,False),('mac-retina-chromium-1440',p.chromium,1440,900,False)]
    for name,engine,w,h,touch in profiles:
        browser=engine.launch()
        ctx=browser.new_context(viewport={'width':w,'height':h},is_mobile=touch,has_touch=touch,device_scale_factor=2 if touch or mac else 1)
        page=ctx.new_page();errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.add_init_script('('+INIT+')()')
        injected=[]
        if patch:
            def rewrite(route):
                original=route.fetch()
                body=original.body()
                assert digest(body)==expected,'Candidate input document differs from baseline'
                assert body.count(b'</body>')==1
                changed=body.replace(b'</body>',patch+b'</body>')
                injected.append(digest(changed))
                route.fulfill(response=original,body=changed)
            page.route(BASE,rewrite)
        record={'profile':name,'viewport':[w,h],'physical_device':False,'os':platform.platform(),'arch':platform.machine(),'native_safari_app':False,'variant':VARIANT,'index_sha256':expected,'sections':[]}
        try:
            response=page.goto(BASE,wait_until='load',timeout=60000)
            assert response and response.ok and digest(response.body())==(injected[0] if patch and injected else expected),'release changed or response mismatch'
            page.wait_for_timeout(1500)
            if patch:
                assert injected and page.locator('#scroll-input-lab-candidate').count()==1
                assert page.evaluate("()=>document.documentElement.dataset.aesoapInputScroll!=='true'")
                record['candidate_html_sha256']=injected[0]
            record['dpr']=page.evaluate('()=>devicePixelRatio')
            if mac: assert record['dpr']==2
            before=page.evaluate('()=>window.__lab')
            record['lcp_ms']=before['lcp'][-1]['v'] if before['lcp'] else None
            record['initial_cls']=cls_max(before['cls']) if 'layout-shift' in before['supported'] else None
            record['supported_metrics']=before['supported']
            for cid in ['ac-home','site-opening','intro','ac-library','wl-4','wl-7']:
                locator=page.locator('#'+cid)
                if not locator.count() or not locator.is_visible():
                    failures.append([name,cid,'missing section']);continue
                locator.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
                page.wait_for_timeout(350)
                page.evaluate(START)
                if touch and name.endswith('chromium'):
                    mode='cdp-touch-emulation'
                    cdp=ctx.new_cdp_session(page)
                    x=w//2;y=int(h*.78)
                    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
                    for i in range(1,13):
                        cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y-i*min(28,int(h*.05))}]})
                        page.wait_for_timeout(38)
                    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
                    cdp.detach()
                elif not touch:
                    mode='playwright-wheel'
                    page.mouse.move(w//2,int(h*.65))
                    for i in range(12):
                        page.mouse.wheel(0,52);page.wait_for_timeout(45)
                else:
                    mode='programmatic-scroll-fallback-no-native-touch'
                    for i in range(12):
                        page.evaluate("()=>window.scrollBy({top:52,behavior:'instant'})");page.wait_for_timeout(45)
                page.wait_for_timeout(250)
                r=page.evaluate(STOP);f=r.pop('frames');header=r.pop('header')
                r.update(section=cid,input=mode,samples=len(f),p50_ms=percentile(f,.5),p95_ms=percentile(f,.95),max_ms=round(max(f),2) if f else None,over_50ms=sum(x>50 for x in f),header_top_max=max([abs(x[0]) for x in header],default=None),header_height_range=[min([x[1] for x in header],default=0),max([x[1] for x in header],default=0)])
                r['horizontal_overflow']=page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
                if mac:
                    r['retina_images']=locator.evaluate("""async e=>{const images=[...e.querySelectorAll('img')].filter(i=>i.getBoundingClientRect().width>1&&i.getBoundingClientRect().height>1&&getComputedStyle(i).visibility!=='hidden');await Promise.all(images.map(i=>i.decode().catch(()=>{})));return images.map(i=>{const s=getComputedStyle(i),b=i.getBoundingClientRect(),nw=i.naturalWidth,nh=i.naturalHeight,scale=s.objectFit==='cover'?Math.max(b.width/nw,b.height/nh):Math.min(b.width/nw,b.height/nh);return {src:(i.currentSrc||i.src).split('/').pop(),native:[nw,nh],css:[Math.round(b.width),Math.round(b.height)],fit:s.objectFit,source_pixels_per_rendered_device_pixel:scale>0&&Number.isFinite(scale)?1/(scale*devicePixelRatio):null}})}""")
                record['sections'].append(r)
                page.screenshot(path=str(OUT/f'{name}-{cid}.png'))
                if patch:
                    page.wait_for_function("()=>document.documentElement.dataset.aesoapInputScroll!=='true'",timeout=5000)
                    assert page.locator('.r7-frame .ac-concept-scene').evaluate("e=>e.naturalWidth>0&&getComputedStyle(e).visibility==='visible'")
                if r['events']<1 or abs(r['distance'])<30 or len(f)<10 or r['horizontal_overflow']:
                    failures.append([name,cid,'scroll/geometry gate',r])
                if r['p95_ms'] is not None and r['p95_ms']>50:failures.append([name,cid,'lab frame budget',r])
                if r['header_top_max'] is None or r['header_top_max']>3 or not (44<=r['header_height_range'][0]<=r['header_height_range'][1]<=77):
                    failures.append([name,cid,'persistent single-row header geometry',r])
            # A real click exercises the demo bag, measuring handler-to-paint via Event Timing when supported.
            bag=page.locator('.r22-global-tools .r22-bag')
            bag.click(timeout=10000)
            assert page.locator('#r8-bag-dialog').is_visible(),'bag not visible'
            page.locator('#r8-bag-dialog .r8-close').click(timeout=10000)
            assert not page.locator('#r8-bag-dialog').is_visible(),'bag did not close'
            page.wait_for_timeout(300)
            final=page.evaluate('()=>window.__lab')
            record['lab_max_observed_interaction_ms']=max((e['v'] for e in final['event']),default=None)
            record['long_tasks_ms']=[e['v'] for e in final['tasks']]
            record['full_lab_cls']=cls_max(final['cls']) if 'layout-shift' in final['supported'] else None
            record['page_errors']=errors
            if errors:failures.append([name,'page errors',errors])
        except Exception as e:
            record['error']=str(e);failures.append([name,str(e)])
        finally:
            results.append(record)
            (OUT/'results.json').write_text(json.dumps({'results':results,'failures':failures},indent=2))
            ctx.close();browser.close()
    after=request.get(BASE+'release.json?audit='+str(time.time_ns())).json()
    if after['index_sha256']!=expected:failures.append(['release drift',expected,after['index_sha256']])
    (OUT/'results.json').write_text(json.dumps({'results':results,'failures':failures},indent=2))
    print(json.dumps({'results':results,'failures':failures},indent=2),flush=True)
    assert not failures,'Independent lab acceptance failed; inspect JSON evidence'
