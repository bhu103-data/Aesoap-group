from pathlib import Path
import sys,subprocess,tempfile,json,io,urllib.request,time
from PIL import Image,ImageOps,ImageFilter,ImageEnhance
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
old=media/'price-paradox-v20.mp4';out=media/'price-paradox-v26.mp4'
assert old.exists() and s.count('media/price-paradox-v20.mp4')==3 and 'unique-imagery-v25' in s
sources={
 'soap':('https://upload.wikimedia.org/wikipedia/commons/4/4c/Bars_of_pure_Marseille_and_Aleppo_soap%2C_2024.jpg','DimiTalen · CC0','https://commons.wikimedia.org/wiki/File:Bars_of_pure_Marseille_and_Aleppo_soap,_2024.jpg'),
 'liquid':('https://upload.wikimedia.org/wikipedia/commons/c/c2/Pexels-pixabay-433624.jpg','congerdesign · CC0','https://commons.wikimedia.org/wiki/File:Pexels-pixabay-433624.jpg'),
 'matcha':('https://upload.wikimedia.org/wikipedia/commons/9/9c/Creamy_Matcha_Latte.jpg','Cali2025 · CC0','https://commons.wikimedia.org/wiki/File:Creamy_Matcha_Latte.jpg'),
 'social':('https://images.pexels.com/photos/607812/pexels-photo-607812.jpeg?auto=compress&cs=tinysrgb&w=1600','Tracy Le Blanc · CC0','https://commons.wikimedia.org/wiki/File:Redes_Sociales.jpg')
}
for name,(url,credit,source) in sources.items():
 dest=media/f'v26-{name}.jpg'
 if not dest.exists():
  for attempt in range(4):
   try:
    request=urllib.request.Request(url,headers={'User-Agent':'AesoapClassroomProject/1.0 (educational media; project repository bhu103-data/Aesoap-group)'})
    with urllib.request.urlopen(request,timeout=25) as response: data=response.read()
    im=Image.open(io.BytesIO(data)).convert('RGB');im.thumbnail((1600,1600));im.save(dest,quality=88,optimize=True);break
   except Exception:
    if attempt==3:raise
    time.sleep(3*(attempt+1))
 with Image.open(dest) as im: im.verify()
# The original 48.55-second film and its centered caption strip remain the master.
# Each photo is inserted only over the picture area, aligned with its original cue.
shots=[
 ('soap',5.45,6.90,media/'v26-soap.jpg'),
 ('liquid',6.90,7.90,media/'v26-liquid.jpg'),
 ('wellness',12.40,14.30,media/'472dc2e849c10ee4dfa3.jpg'),
 ('matcha',14.85,16.85,media/'v26-matcha.jpg'),
 ('social',25.75,27.45,media/'v26-social.jpg'),
]
def panel(path,dest):
 im=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
 # Full-bleed softened surroundings, with the original photo fully visible.
 bg=ImageOps.fit(im,(1920,880),method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(32))
 bg=ImageEnhance.Brightness(bg).enhance(.58)
 fg=ImageOps.contain(im,(1792,840),method=Image.Resampling.LANCZOS)
 bg.paste(fg,((1920-fg.width)//2,(880-fg.height)//2))
 bg.save(dest,quality=95)
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(old)]
 graph=[];last='[0:v]'
 for i,(name,start,end,path) in enumerate(shots,1):
  dest=t/f'{name}.jpg';panel(path,dest)
  cmd+=['-loop','1','-framerate','20','-i',str(dest)]
  graph.append(f'[{i}:v]format=yuv420p[photo{i}]')
  result=f'[v{i}]'
  graph.append(f"{last}[photo{i}]overlay=x=0:y=0:enable='gte(t,{start})*lt(t,{end})':shortest=1{result}")
  last=result
 cmd+=['-filter_complex',';'.join(graph),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def audio_hash(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert audio_hash(old)==audio_hash(out)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (info['width'],info['height'],int(info['nb_frames']))==(1920,1080,971)
assert abs(float(info['duration'])-48.55)<.05
(media/'film-photo-credits-v26.txt').write_text('Illustrative photo cutaways, not evidence of brand pricing, consumer behavior, or endorsements.\n'+'\n'.join(f'{name}: {credit} | {url}' for name,(_,credit,url) in sources.items())+'\nWellness: existing student concept image, not a real customer or endorsement.\nAll photos are displayed with crop/scale/background treatment.\n')
s=s.replace('media/price-paradox-v20.mp4','media/price-paradox-v26.mp4')
s=s.replace('</body>','<meta name="aesoap-film-edition" content="photo-cutaways-v26"></body>',1)
p.write_text(s)
print('V26: 5 unique photo cutaways, 8.05 seconds of inserts; 971 frames, 48.55s, audio stream unchanged, original caption strip preserved.')
