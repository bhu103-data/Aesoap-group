from pathlib import Path
import sys, subprocess, tempfile, json
site=Path(sys.argv[1]).resolve()
media=site/'media'
p=site/'index.html'
s=p.read_text()
original=media/'6f95781b3108587fccd4.mp4'
approved=media/'price-paradox-v11.mp4'
photo=media/'retailer-v7-5.jpg'
out=media/'price-paradox-v16.mp4'
poster=media/'price-paradox-v16.jpg'
for f in [original,approved,photo]: assert f.is_file(),f
def ff(*args):
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_threads','2','-filter_complex_threads','2',*map(str,args)],check=True)
serif='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
sans='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
with tempfile.TemporaryDirectory() as d:
 t=Path(d)
 def card(path,ending=False):
  title='More than soap.' if ending else 'The price paradox.'
  sub='Design. Experience. Identity.' if ending else 'An everyday object. An extraordinary price.'
  tag='THE EVERYDAY / A CULTURAL SIGNAL' if ending else 'OBJECT & RITUAL / A STUDENT FILM'
  filter=('[1:v]scale=720:820:force_original_aspect_ratio=decrease:flags=lanczos,'
    'pad=720:820:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1[photo];'
    '[0:v][photo]overlay=1100:130,'
    'drawbox=x=100:y=105:w=850:h=2:color=0x9d8463:t=fill,'
    f"drawtext=fontfile={sans}:text='{tag}':fontsize=26:fontcolor=0x78634b:x=100:y=145,"
    f"drawtext=fontfile={serif}:text='{title}':fontsize=85:fontcolor=0x292a22:x=100:y=340,"
    f"drawtext=fontfile={sans}:text='{sub}':fontsize=32:fontcolor=0x55594e:x=105:y=475,"
    f"drawtext=fontfile={sans}:text='CREATOR SATIRE / NOT AN OFFICIAL CAMPAIGN':fontsize=24:fontcolor=0x55594e:x=105:y=920,"
    'setsar=1,format=yuv420p')
  ff('-f','lavfi','-i','color=c=0xf5f1e8:s=1920x1080:r=20','-loop','1','-framerate','20','-i',photo,'-filter_complex',filter,'-frames:v','50','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','17',path)
 card(t/'opening.mp4');card(t/'closing.mp4',True)
 ff('-i',t/'opening.mp4','-frames:v','1','-q:v','2',poster)
 # Return to the original image stream, not the already re-encoded V11 picture.
 # Scale for projection without claiming restored native detail or adding motion frames.
 ff('-i',t/'opening.mp4','-i',original,'-i',t/'closing.mp4','-i',approved,
    '-filter_complex','[0:v]setsar=1[v0];[1:v]scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p[v1];[2:v]setsar=1[v2];[v0][v1][v2]concat=n=3:v=1:a=0[v]',
    '-map','[v]','-map','3:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-r','20','-c:a','copy','-movflags','+faststart',out)
def probe(f):
 return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
v,a=probe(out)
assert v['width']==1920 and v['height']==1080 and int(v['nb_frames'])==971
assert abs(float(v['duration'])-48.55)<.05
def audio_hash(f):
 return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert audio_hash(out)==audio_hash(approved)
assert s.count('media/price-paradox-v11.mp4')==3
assert s.count('media/price-paradox-v10.jpg')==2
s=s.replace('media/price-paradox-v11.mp4','media/price-paradox-v16.mp4').replace('media/price-paradox-v10.jpg','media/price-paradox-v16.jpg')
s=s.replace(' · Scroll Edition V15</title>',' · Film Master V16</title>',1)
assert 'id="transformation"' not in s and 'scroll-ritual-v15' in s
p.write_text(s)
print('V16: 1920x1080 projection master, 971 original-timing frames, 48.55s, approved audio identical:',audio_hash(out).decode())
