import json,re,subprocess,sys,tempfile
from pathlib import Path
site=Path(sys.argv[1]).resolve(); html=(site/'index.html').read_text(); fps=60; W,H=640,486
scale=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,format=yuv420p'
def seq(n):return [site/p for p in json.loads(re.search(r'const '+n+r'=(\[.*?\])\.map',html).group(1))]
def img(n):return site/re.search(r'\ssrc="([^"]+)"',re.search(r'<img\b[^>]*\bid="'+n+r'"[^>]*>',html).group()).group(1)
b,l=seq('bridgeFrames'),seq('liquidFrames'); bottle=img('atelierBottle'); ritual=site/re.search(r'ritualPhoto.src="([^"]+)"',html).group(1)
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp); parts=[]
 def run(args):
  out=tmp/f'{len(parts)}.mp4';subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2','-filter_threads','2','-filter_complex_threads','2',*args,'-an','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-pix_fmt','yuv420p','-r','60','-movflags','+faststart',str(out)],check=True);parts.append(out)
 def hold(p,t):run(['-loop','1','-framerate','60','-i',str(p),'-vf',scale,'-t',str(t)])
 def motion(frames,t):
  d=tmp/f'frames{len(parts)}';d.mkdir()
  for i,p in enumerate(frames+[frames[-1]]*3):(d/f'{i:04}.jpg').symlink_to(p)
  run(['-framerate',str((len(frames)-1)/t),'-i',str(d/'%04d.jpg'),'-vf',scale+',minterpolate=fps=60:mi_mode=blend','-t',str(t)])
 def fade(a,b,t):
  run(['-loop','1','-framerate','60','-i',str(a),'-loop','1','-framerate','60','-i',str(b),'-filter_complex',f"[0:v]{scale}[a];[1:v]{scale}[b];[a][b]xfade=transition=fade:duration={t}:offset=0,format=yuv420p",'-t',str(t)])
 hold(b[0],1);motion(b,2);motion(l,4.8);fade(l[-1],bottle,1.6);hold(bottle,1);fade(bottle,ritual,.7);hold(ritual,.9)
 listing=tmp/'parts.txt';listing.write_text(''.join(f"file '{p}'\n" for p in parts));subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-c','copy','-movflags','+faststart',str(site/'media'/'transformation-v6-60fps.mp4')],check=True)
# Apply the player enhancement only after successful encoding.
p=site/'index.html';js=Path(__file__).with_name('native-motion.js').read_text()
pattern=r'<script\b[^>]*>(?:(?!</script>).)*?const liquidFrames=(?:(?!</script>).)*?</script>'
h,n=re.subn(pattern,lambda m:'<script>'+js+'</script>',html,flags=re.S);assert n==1,n
css='''<style id="motion-v6">.atelier-visual #atelierMotionVideo{width:100%;height:100%;display:block;position:absolute;inset:0;object-fit:contain;background:#31271d}.atelier:fullscreen #atelierMotionVideo,.atelier.premiere-theater #atelierMotionVideo{object-fit:contain;min-height:0}#vdeck #transformation #atelierMotionVideo{width:100%!important;height:100%!important;object-fit:contain!important;position:relative!important;inset:auto!important;display:block}</style>'''
p.write_text(h.replace('</head>',css+'</head>',1))
