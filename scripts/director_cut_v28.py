from pathlib import Path
import sys,subprocess,tempfile,json
from PIL import Image,ImageOps,ImageEnhance
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
base=media/'price-paradox-v20.mp4';prev=media/'price-paradox-v27.mp4';out=media/'price-paradox-v28.mp4'
assert 'photo-motion-v27' in s and s.count('media/price-paradox-v27.mp4')==3
# Motif: object -> audience -> attention. No new claims, voices or imagery.
# Keep the question/reaction and punchline in the source picture.
# Each shot has its own framing and movement rather than an identical zoom.
shots=[
 ('soap',109,138,'v26-soap.jpg','wide',.024,0.50,0.50,False,False),
 ('liquid',138,188,'v26-liquid.jpg','wide',.012,0.50,0.50,False,False),
 ('wellness',248,286,'472dc2e849c10ee4dfa3.jpg','portrait',.0,0.50,0.50,True,True),
 ('matcha',297,337,'v26-matcha.jpg','portrait',.028,0.50,0.50,False,True),
 ('social',515,549,'v26-social.jpg','wide',.0,0.50,0.50,False,False),
]
def panel(file,mode,dest):
 im=ImageOps.exif_transpose(Image.open(file)).convert('RGB')
 # Restrained saturation adjustment; preserve natural skin and product color.
 im=ImageEnhance.Color(im).enhance(.91)
 # Never crop away part of a photo when a different aspect ratio is needed.
 # Use editorial matte rather than a repeated blurred copy of the image.
 bg=Image.new('RGB',(1920,880),(38,34,27))
 if mode=='wide':
  fg=ImageOps.contain(im,(1900,868),method=Image.Resampling.LANCZOS)
 else:
  fg=ImageOps.contain(im,(1792,864),method=Image.Resampling.LANCZOS)
 bg.paste(fg,((1920-fg.width)//2,(880-fg.height)//2))
 bg.save(dest,quality=96)
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)];g=[];last='[0:v]'
 for i,(name,a,b,file,mode,zoom,cx,cy,fadein,fadeout) in enumerate(shots,1):
  n=b-a;dest=t/f'{name}.jpg';panel(media/file,mode,dest);cmd+=['-i',str(dest)]
  # 2x processing canvas for smooth low-amplitude motion.
  filt=f"[{i}:v]scale=3840:1760,zoompan=z='1+{zoom}*on/{max(1,n-1)}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d={n}:s=1920x880:fps=20,format=yuva420p"
  if fadein:filt+=',fade=t=in:s=0:n=3:alpha=1'
  if fadeout:filt+=f',fade=t=out:s={n-4}:n=3:alpha=1'
  filt+=f',setpts=PTS-STARTPTS+{a}/(20*TB)[photo{i}]';g.append(filt)
  dst=f'[v{i}]';g.append(f"{last}[photo{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(n,{a})*lt(n,{b})'{dst}");last=dst
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(prev)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
s=s.replace('media/price-paradox-v27.mp4','media/price-paradox-v28.mp4')
s=s.replace('content="photo-motion-v27"','content="director-cut-v28"',1)
p.write_text(s)
(media/'director-cut-v28.json').write_text(json.dumps({'purpose':'Satirical classroom brand film','duration':48.55,'fps':20,'cutaways':[{'id':name,'start_frame':a,'end_frame_exclusive':b,'image':file,'framing':mode,'zoom':zoom,'fade_in':fi,'fade_out':fo} for name,a,b,file,mode,zoom,cx,cy,fi,fo in shots],'audio_md5':ah(out).decode(),'review':'Technical checks only; full human viewing/listening not yet verified'},indent=2))
print('V28: differentiated framing/movement, 9.55 seconds of photo inserts, preserved reaction and punchline, original audio and 971-frame timeline.')
