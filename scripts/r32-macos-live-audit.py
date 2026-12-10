"""Live release audit on a macOS hosted runner; report Safari separately."""
import hashlib, json, pathlib, re, subprocess, time, urllib.request
from playwright.sync_api import sync_playwright
base='https://bhu103-data.github.io/Aesoap-group/'
out=pathlib.Path('mac-release-evidence');out.mkdir(exist_ok=True)
def get(path):
 req=urllib.request.Request(base+path,headers={'Cache-Control':'no-cache','Pragma':'no-cache','User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15'})
 with urllib.request.urlopen(req,timeout=20) as r:return r.read()
for attempt in range(30):
 try:
  tag=str(time.time_ns())
  m=json.loads(get('release.json?mac_audit='+tag))
  h=get('index.html?mac_audit='+tag)
  assert hashlib.sha256(h).hexdigest()==m['index_sha256'],'HTML/manifest mismatch'
  assert m.get('first_paint_revision') in ('281-r32-candidate','281-r34-current-photo-candidate'),'Required first-paint repair not live'
  assert m.get('library_layout_revision')=='r30-two-column-editorial-candidate','Library upgrade not live'
  assert m.get('classroom_order_revision')=='minji-brand-before-library','Classroom order not live'
  break
 except Exception as e:
  print('Release propagation:',attempt,str(e),flush=True)
  if attempt==29:raise
  time.sleep(15)
(out/'release.json').write_text(json.dumps(m,indent=2))
rev=m['entry_revision']
url=base+'?release=281-r1&mac_audit='+str(time.time_ns())+'#intro'
checks="""()=>{const r=document.documentElement,h=document.querySelector('#art-catalogue .ac-hero'),f=document.querySelector('.r20-reading-study'),i=document.querySelector('.r7-frame .ac-concept-scene');return {release:r.dataset.aesoapRelease,url:new URL(location.href).searchParams.get('release'),boot:r.dataset.aesoapBoot,photo:i?.naturalWidth||0,library:!!document.querySelector('#r30-library-desktop-composition'),reader:!!f,clean:!document.querySelector('.r8-motion-toggle,[data-animation-control]'),templates:document.querySelectorAll('template[id^=wl-original]').length,order:document.getElementById('wl-2')?.nextElementSibling?.id,overflow:document.documentElement.scrollWidth>innerWidth+2,hash:location.hash}}"""
def verify(x):
 assert x['release']==x['url']==rev,x
 assert x['boot']=='ready' and x['photo']>=1600 and x['library'] and x['reader'] and x['clean'],x
 assert x['templates']==11 and x['order']=='wl-1' and not x['overflow'],x
 assert x['hash']=='#ac-home',x
report={'platform':subprocess.check_output(['sw_vers'],text=True),'release':rev,'webkit':[],'native_safari':{}}
with sync_playwright() as p:
 browser=p.webkit.launch()
 for w,h in [(1440,900),(1920,1080),(1280,720)]:
  ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2,reduced_motion='no-preference')
  page=ctx.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  response=page.goto(url,wait_until='load',timeout=60000)
  assert response is not None and response.ok, 'Navigation response missing or failed'
  received=hashlib.sha256(response.body()).hexdigest()
  assert received==m['index_sha256'],{'expected':m['index_sha256'],'received':received,'viewport':[w,h]}
  page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'",timeout=25000)
  v=page.evaluate(checks);verify(v)
  page.screenshot(path=str(out/f'webkit-{w}-home.png'))
  study=page.locator('.r20-reading-study');study.scroll_into_view_if_needed()
  page.wait_for_function("()=>{const f=document.querySelector('.r20-reading-study');return f?.classList.contains('r20-reading-active')&&getComputedStyle(f.querySelector('.r22-page')).animationPlayState==='running'}",timeout=15000)
  page.screenshot(path=str(out/f'webkit-{w}-library.png'))
  page.locator('#art-catalogue .ac-hero').scroll_into_view_if_needed()
  page.wait_for_function("()=>!document.querySelector('.r20-reading-study').classList.contains('r20-reading-active')",timeout=15000)
  response=page.goto(url,wait_until='load',timeout=60000)
  assert response is not None and response.ok, 'Navigation response missing or failed'
  received=hashlib.sha256(response.body()).hexdigest()
  assert received==m['index_sha256'],{'expected':m['index_sha256'],'received':received,'viewport':[w,h]}
  page.wait_for_function("()=>document.documentElement.dataset.aesoapBoot==='ready'",timeout=25000)
  verify(page.evaluate(checks))
  assert not errs,errs
  assert page.evaluate('window.devicePixelRatio')==2
  report['webkit'].append({'viewport':[w,h],'devicePixelRatio':2,'status':'pass','release':rev,'browser_response_sha256':received})
  ctx.close()
 browser.close()
(out/'report.json').write_text(json.dumps(report,indent=2))
# Native Safari is a separate test: inability to launch is never called a pass.
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
driver=None
try:
 subprocess.run(['/usr/bin/safaridriver','--version'],check=True)
 subprocess.run(['sudo','/usr/bin/safaridriver','--enable'],check=True,timeout=30)
 driver=webdriver.Safari()
 driver.set_window_size(1440,900)
 driver.set_page_load_timeout(60)
 driver.get(url)
 WebDriverWait(driver,30).until(lambda d:d.execute_script("return document.documentElement.dataset.aesoapBoot==='ready'"))
 v=driver.execute_script('return ('+checks+')()');verify(v)
 driver.save_screenshot(str(out/'native-safari-home.png'))
 driver.execute_script("const f=document.querySelector('.r20-reading-study');const r=f.getBoundingClientRect();window.scrollTo(0,window.scrollY+r.top-(innerHeight-r.height)/2)")
 native_state="""return (()=>{const f=document.querySelector('.r20-reading-study'),p=f?.querySelector('.r22-page'),r=f?.getBoundingClientRect();return {hidden:document.hidden,visibility:document.visibilityState,focus:document.hasFocus(),reduced:matchMedia('(prefers-reduced-motion: reduce)').matches,pageActive:document.documentElement.dataset.aesoapPageActive,active:f?.classList.contains('r20-reading-active'),animation:p?getComputedStyle(p).animationPlayState:null,animationName:p?getComputedStyle(p).animationName:null,rect:r?{top:r.top,bottom:r.bottom,width:r.width,height:r.height}:null,viewport:[innerWidth,innerHeight],scrollY:window.scrollY}})()"""
 try:
  WebDriverWait(driver,20).until(lambda d:d.execute_script("const f=document.querySelector('.r20-reading-study');return f.classList.contains('r20-reading-active')&&getComputedStyle(f.querySelector('.r22-page')).animationPlayState==='running'"))
 except Exception:
  state=driver.execute_script(native_state)
  print('Native Safari reading diagnostics:',json.dumps(state),flush=True)
  (out/'native-reading-diagnostics.json').write_text(json.dumps(state,indent=2))
  driver.save_screenshot(str(out/'native-safari-reading-failed.png'))
  raise
 report['native_reading_state']=driver.execute_script(native_state)
 driver.save_screenshot(str(out/'native-safari-library.png'))
 driver.get(url)
 WebDriverWait(driver,30).until(lambda d:d.execute_script("return document.documentElement.dataset.aesoapBoot==='ready'"))
 verify(driver.execute_script('return ('+checks+')()'))
 assert hashlib.sha256(get('index.html?mac_audit='+str(time.time_ns()))).hexdigest()==m['index_sha256'],'Live release changed during native test'
 report['native_safari']={'status':'pass','capabilities':driver.capabilities}
except Exception as e:
 report['native_safari']={'status':'not_verified','error':str(e)}
 raise
finally:
 if driver:
  try:driver.quit()
  except Exception:pass
 (out/'report.json').write_text(json.dumps(report,indent=2,default=str))
