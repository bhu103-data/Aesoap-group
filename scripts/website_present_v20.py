from pathlib import Path
import sys,ast,subprocess,tempfile,json,os
from PIL import Image,ImageDraw,ImageFont
site=Path(sys.argv[1]).resolve(); p=site/'index.html';s=p.read_text();media=site/'media'
old=media/'price-paradox-v17.mp4';out=media/'price-paradox-v20.mp4'
assert old.is_file() and 'Visual Presentation V19' in s
tree=ast.parse(Path(__file__).with_name('cinema_caption_v17.py').read_text())
cues=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cues' for t in n.targets))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',54)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
W,H=1920,200
def width(t):
 b=font.getbbox(t);return b[2]-b[0]
def lines(t):
 if width(t)<=1350:return [t]
 words=t.split()
 pairs=[(' '.join(words[:i]),' '.join(words[i:])) for i in range(1,len(words))]
 pairs=[pair for pair in pairs if max(map(width,pair))<=1350]
 assert pairs,t
 return list(min(pairs,key=lambda pair:abs(width(pair[0])-width(pair[1]))))
def centered(draw,t,f,y,fill):
 b=draw.textbbox((0,0),t,font=f);w=b[2]-b[0];h=b[3]-b[1]
 x=(W-w)//2-b[0]; yy=y-h//2-b[1]
 draw.text((x,yy),t,font=f,fill=fill)
 # Ink bounding box, independently centered per line.
 assert abs((x+b[0])-(W-(x+b[2])))<=1
 assert x+b[0]>=120 and x+b[2]<=W-120
def card(path,text=''):
 im=Image.new('RGB',(W,H),'#171713');d=ImageDraw.Draw(im)
 if text:
  ll=lines(text)
  for line,y in zip(ll,[76] if len(ll)==1 else [47,104]):centered(d,line,font,y,'#f5f4ee')
 centered(d,'Illustrative satire · Not actual brand history, pricing or customer data.',small,161,'#d4cdc1')
 im.save(path)
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);blank=t/'blank.png';card(blank);cards=[]
 for i,(start,end,line) in enumerate(cues):
  q=t/f'cue-{i}.png';card(q,line);cards.append(q)
 for i in range(971):
  rel=i/20-2.5
  match=next((j for j,(a,b,_) in enumerate(cues) if a-1e-7<=rel<b-1e-7),None)
  (t/f'{i:04d}.png').symlink_to(blank if match is None else cards[match])
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_threads','2','-filter_complex_threads','2','-i',str(old),'-framerate','20','-i',str(t/'%04d.png'),'-filter_complex',"[0:v][1:v]overlay=x=0:y=880:enable='gte(n,50)*lt(n,921)',format=yuv420p[v]",'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart',str(out)],check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(old)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert int(v['nb_frames'])==971 and abs(float(v['duration'])-48.55)<.05
assert s.count('media/price-paradox-v17.mp4')==3
s=s.replace('media/price-paradox-v17.mp4','media/price-paradox-v20.mp4')
s=s.replace('aria-label="Enter website full screen">Full screen</button>','aria-label="Enter website presentation">Present website</button>',1)
css="""<style id="website-present-v20">
#web-presentation-controls{display:none}
body.web-presenting:not(.vdeck-on) #web-presentation-controls{display:flex;align-items:center;gap:14px;position:fixed;z-index:9000;bottom:18px;left:50%;transform:translateX(-50%);padding:8px 12px;border:1px solid #b9ad98;background:#f5f1e8;color:#262820;box-shadow:0 3px 18px #24251f20}
#web-presentation-controls button{font:13px/1.25 Arial,sans-serif;background:none;border:1px solid #9c907e;border-radius:0;color:inherit;padding:8px 10px;white-space:nowrap}
#web-presentation-controls button:disabled{opacity:.4}
#web-present-count{font:12px/1.3 Arial,sans-serif;white-space:nowrap;font-variant-numeric:tabular-nums}
body.web-presenting:not(.vdeck-on) #web-story .wl-tools,body.web-presenting:not(.vdeck-on) #web-story .visual-v18-detail,body.web-presenting:not(.vdeck-on) #web-story .web-chapter>.notes{display:none!important}
body.web-presenting:not(.vdeck-on) #web-story>section{scroll-margin-top:var(--web-nav-height,64px);scroll-margin-bottom:64px}
body.web-presenting:not(.vdeck-on) #web-story{padding-bottom:70px}
</style>"""
markup="""<div id="web-presentation-controls" role="group" aria-label="Website presentation controls" hidden><button id="web-present-prev" type="button" aria-label="Previous chapter">← Previous</button><span id="web-present-count" aria-live="polite">01 / 19</span><button id="web-present-next" type="button" aria-label="Next chapter">Next →</button><button id="web-present-exit" type="button">Exit</button></div>"""
js="""<script id="website-present-behavior-v20">
(()=>{'use strict';const $=id=>document.getElementById(id),btn=$('web-fullscreen'),bar=$('web-presentation-controls'),prev=$('web-present-prev'),next=$('web-present-next'),count=$('web-present-count');
const ids=['site-opening','intro','compare','retail','parody','value','reviews','audience',...Array.from({length:11},(_,i)=>'wl-'+(i+1))],sections=ids.map($),reduced=matchMedia('(prefers-reduced-motion: reduce)');
let active=false,frame=0,index=0,target=-1,clearTarget=0;
function refresh(){frame=0;if(!active)return;const top=document.querySelector('body>header').getBoundingClientRect().height+Math.min(100,innerHeight*.12);let i=0;for(let j=0;j<sections.length;j++)if(sections[j].getBoundingClientRect().top<=top)i=j;index=target>=0?target:i;count.textContent=String(index+1).padStart(2,'0')+' / '+sections.length;prev.disabled=index===0;next.disabled=index===sections.length-1}
function queue(){if(!frame)frame=requestAnimationFrame(refresh)}
function go(delta){if(!active)return;refresh();const i=Math.max(0,Math.min(sections.length-1,index+delta));document.querySelectorAll('#web-story video').forEach(v=>{if(!sections[i].contains(v))v.pause()});target=i;clearTimeout(clearTarget);sections[i].scrollIntoView({block:'start',behavior:reduced.matches?'instant':'smooth'});refresh();clearTarget=setTimeout(()=>{target=-1;queue()},700)}
function label(){btn.textContent=active?'Exit presentation':'Present website';btn.setAttribute('aria-label',active?'Exit website presentation':'Enter website presentation')}
function end(){active=false;target=-1;clearTimeout(clearTarget);bar.hidden=true;document.body.classList.remove('web-presenting');label();if(document.fullscreenElement)document.exitFullscreen().catch(()=>{})}
function start(){if(document.body.classList.contains('vdeck-on'))return;active=true;bar.hidden=false;document.body.classList.add('web-presenting');label();refresh();if(!document.fullscreenElement&&document.documentElement.requestFullscreen)document.documentElement.requestFullscreen().catch(()=>{})}
btn.addEventListener('click',e=>{e.stopImmediatePropagation();active?end():start()},true);
prev.onclick=()=>go(-1);next.onclick=()=>go(1);$('web-present-exit').onclick=end;
window.addEventListener('scroll',queue,{passive:true});window.addEventListener('resize',queue,{passive:true});
window.addEventListener('keydown',e=>{if(!active||document.body.classList.contains('vdeck-on')||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.target.closest?.('video,input,select,textarea,button,a,[contenteditable=true]'))return;if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();go(e.key==='ArrowRight'?1:-1)}else if(e.key==='Escape')end()});
document.addEventListener('fullscreenchange',()=>{label();queue()});new MutationObserver(()=>{if(active&&document.body.classList.contains('vdeck-on'))end()}).observe(document.body,{attributes:true,attributeFilter:['class']});label();
})();
</script>"""
s=s.replace('</body>',css+markup+js+'</body>',1).replace(' · Visual Presentation V19</title>',' · Website Presentation V20</title>',1)
assert 'id="transformation"' not in s
p.write_text(s)
print('V20: centered ink bounds for 28 subtitle cues; same 971 frames and audio; native website presentation controls')
