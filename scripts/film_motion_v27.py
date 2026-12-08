from pathlib import Path
import sys, subprocess, tempfile, json, ast
from PIL import Image,ImageOps,ImageFilter,ImageEnhance
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
base=media/'price-paradox-v20.mp4';approved=media/'price-paradox-v26.mp4';out=media/'price-paradox-v27.mp4'
assert 'photo-cutaways-v26' in s and s.count('media/price-paradox-v26.mp4')==3
shots=[('soap',109,138,'v26-soap.jpg',True,False),('liquid',138,158,'v26-liquid.jpg',False,True),('wellness',248,286,'472dc2e849c10ee4dfa3.jpg',True,True),('matcha',297,337,'v26-matcha.jpg',True,True),('social',515,549,'v26-social.jpg',True,True)]
# Use the same photographs and original caption master. The first two inserts
# form a single uninterrupted visual thought, with no flash of the original.
def panel(path,dest):
 im=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
 bg=ImageOps.fit(im,(1920,880),method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(38))
 bg=ImageEnhance.Brightness(bg).enhance(.55)
 fg=ImageOps.contain(im,(1740,820),method=Image.Resampling.LANCZOS)
 bg.paste(fg,((1920-fg.width)//2,(880-fg.height)//2))
 bg.save(dest,quality=96)
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)];g=[];last='[0:v]'
 for i,(name,a,b,file,fadein,fadeout) in enumerate(shots,1):
  n=b-a; dest=t/f'{name}.jpg';panel(media/file,dest);cmd+=['-i',str(dest)]
  filt=f"[{i}:v]scale=3840:1760,zoompan=z='1+0.035*on/{max(1,n-1)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1920x880:fps=20,format=yuva420p"
  if fadein:filt+=',fade=t=in:s=0:n=3:alpha=1'
  if fadeout:filt+=f',fade=t=out:s={n-4}:n=3:alpha=1'
  filt+=f',setpts=PTS-STARTPTS+{a}/(20*TB)[photo{i}]';g.append(filt)
  dst=f'[v{i}]';g.append(f"{last}[photo{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(n,{a})*lt(n,{b})'{dst}");last=dst
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(approved)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
s=s.replace('media/price-paradox-v26.mp4','media/price-paradox-v27.mp4')
s=s.replace('content="photo-cutaways-v26"','content="photo-motion-v27"',1)
s=s.replace('</body>',"""<script id="film-motion-v27">(()=>{function init(){if(!document.body.classList.contains('unique-imagery'))return false;const cap=document.querySelector('#parody .final-film-caption');if(cap){const a=document.createElement('a');a.href='media/film-photo-credits-v26.txt';a.textContent='Image credits';a.target='_blank';a.rel='noopener noreferrer';a.style.cssText='color:inherit;text-decoration:underline;text-underline-offset:3px;font-size:11px';cap.append(a)}return true}if(!init()){const o=new MutationObserver(()=>{if(init())o.disconnect()});o.observe(document.body,{attributes:true,attributeFilter:['class']})}})();</script></body>""",1)
p.write_text(s)
print('V27: five existing photographs, 3.5% gentle push-in, three-frame fades, original 971 frames and audio stream preserved.')
