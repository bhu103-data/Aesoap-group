from pathlib import Path
import sys, subprocess, tempfile, json, math, wave
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
site=Path(sys.argv[1]).resolve(); media=site/'media'; p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v30.mp4';source=media/'6f95781b3108587fccd4.mp4';out=media/'price-paradox-v31.mp4'
assert 'director-animation-v30' in s and s.count('media/price-paradox-v30.mp4')==3
def pcm(file):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:a:0','-ac','1','-ar','8000','-f','s16le','-']),np.int16).astype(np.float64)
def correlation(a,b):
 n=1<<(len(a)+len(b)-1).bit_length()
 c=np.fft.irfft(np.fft.rfft(a,n)*np.conj(np.fft.rfft(b,n)),n)
 l=int(np.argmax(c));l=l if l<n//2 else l-n
 return l/8000,float(c.max()/np.linalg.norm(a)/np.linalg.norm(b))
lag,score=correlation(pcm(base),pcm(source))
assert score>.90 and abs(lag)<.3,(lag,score)
delay=round((2.5-lag)*1000)
# The opening picture is 2.5s longer than the source; the source speech was not.
# Align speech to the existing source-derived subtitle and picture offset.
# No dialogue change, new music or artificial speech.
shots=[('audience',218,286),('distinctive',337,416),('creator',438,515),('botanical',557,618),('ritual',668,716)]
# All shots use purposeful illustrations, never fictitious product evidence.
W,H=960,440
ink=(52,42,31);olive=(91,100,65);gold=(164,123,69);amber=(133,72,29);paper=(231,219,193);cream=(248,239,219);dark=(42,38,29)
Y,X=np.mgrid[0:H,0:W];rng=np.random.default_rng(2031)
grain=rng.normal(0,0.65,(H,W))
def backdrop(dark_mode=False):
 light=np.clip(1-np.sqrt(((X-370)/850)**2+((Y-85)/470)**2),0,1)
 lo=np.array([24,25,19] if dark_mode else [181,163,132]);hi=np.array([79,75,50] if dark_mode else [242,231,211])
 pix=lo[None,None,:]+light[:,:,None]*(hi-lo)[None,None,:]+grain[:,:,None]
 return Image.fromarray(np.uint8(np.clip(pix,0,255)),'RGB')
BG=[backdrop(),backdrop(True)]
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def line(d,pts,fill,width=2):d.line([(round(x),round(y)) for x,y in pts],fill=fill,width=width,joint='curve')
def ellipse(d,x,y,rx,ry,fill=None,outline=None,width=1):d.ellipse((round(x-rx),round(y-ry),round(x+rx),round(y+ry)),fill=fill,outline=outline,width=width)
def bottle(d,x,y,k=1,liquid=1):
 def rect(a,b,c,e):return (round(x+a*k),round(y+b*k),round(x+c*k),round(y+e*k))
 d.rounded_rectangle(rect(-47,-100,47,108),radius=max(1,round(16*k)),fill=(91,51,27),outline=(65,40,21),width=2)
 d.rounded_rectangle(rect(-39,97-189*liquid,39,97),radius=max(1,round(9*k)),fill=(145,82,36))
 d.rounded_rectangle(rect(-36,-22,36,58),radius=2,fill=cream)
 for j,w in enumerate([32,43,25]):line(d,[(x-w*k/2,y+(-5+13*j)*k),(x+w*k/2,y+(-5+13*j)*k)],(136,123,101),max(1,round(k)))
 d.rounded_rectangle(rect(-20,-125,20,-99),radius=3,fill=ink)
 d.rounded_rectangle(rect(-23,-143,23,-124),radius=3,fill=ink)
 d.rounded_rectangle(rect(-5,-149,51,-137),radius=3,fill=ink)
 line(d,[(x-33*k,y-74*k),(x-33*k,y+75*k)],(188,129,67),max(1,round(2*k)))
def drop(d,x,y,r,col):
 d.polygon([(x,y-r*1.8),(x-r*.83,y),(x+r*.83,y)],fill=col)
 ellipse(d,x,y+r*.2,r,r*.9,col)
def leaf(d,x,y,angle,length=46,col=olive):
 ux,uy=math.cos(angle),math.sin(angle);vx,vy=-uy,ux
 pts=[]
 for i in range(21):
  t=i/20;w=math.sin(math.pi*t)*length*.27;pts.append((x+length*t*ux+w*vx,y+length*t*uy+w*vy))
 for i in range(20,-1,-1):
  t=i/20;w=math.sin(math.pi*t)*length*.27;pts.append((x+length*t*ux-w*vx,y+length*t*uy-w*vy))
 d.polygon(pts,fill=col)
 line(d,[(x,y),(x+length*ux,y+length*uy)],(154,158,112),1)
def frame(kind,n,a,b):
 t=(n-a)/max(1,b-a-1);e=ease(t)
 im=BG[int(kind in ('creator','botanical'))].copy();d=ImageDraw.Draw(im)
 if kind=='audience':
  # Discrete individual silhouettes, narrowing the focus without demographic claims.
  for k,x in enumerate([226,353,480,607,734]):
   f=ease((t-k*.055)/.42);y=210+38*(1-f);c=(120,106,85) if k!=2 else (65,72,47)
   ellipse(d,x,y-53,24,27,c)
   d.rounded_rectangle((x-40,y-16,x+40,y+79),radius=30,fill=c)
  rad=92-29*e;ellipse(d,480,211,rad,rad+20,outline=gold,width=3)
  line(d,[(150,340),(810,340)],(160,141,109))
 elif kind=='distinctive':
  # Ordinary packages move apart to reveal the singular amber object.
  for k,x0 in enumerate([330,425,535,630]):
   x=x0+(x0-480)*e*.65;h=142+(k%2)*25
   d.rounded_rectangle((x-31,310-h,x+31,310),radius=4,fill=(163,153,131),outline=(129,117,96),width=1)
   line(d,[(x-15,246),(x+15,246)],(199,187,165))
  ellipse(d,480,325,166,16,(156,139,110))
  bottle(d,480,221-16*e,.82+.20*e)
 elif kind=='creator':
  # Parcel -> anonymous channels, visualizes outreach rather than endorsements.
  for k,(x,y) in enumerate([(192,146),(480,112),(768,146)]):
   f=ease((t-k*.08)/.60); yy=y+45*(1-f)
   d.rounded_rectangle((x-63,yy-64,x+63,yy+99),radius=13,fill=(57,53,41),outline=(145,129,96),width=2)
   d.rounded_rectangle((x-52,yy-51,x+52,yy+77),radius=5,fill=(205,189,156))
   ellipse(d,x,yy-7,18,18,(111,101,75))
   line(d,[(x-33,yy+35),(x+33,yy+35)],(125,110,84),3)
   line(d,[(x-33,yy+48),(x+12,yy+48)],(125,110,84),2)
   xx=480+(x-480)*f;yyy=342+(yy+107-342)*f
   line(d,[(480,342),(xx,yyy)],(174,145,94),2)
  d.rounded_rectangle((434,310,526,375),radius=5,fill=(174,140,89),outline=(204,173,119),width=2)
  line(d,[(480,310),(480,375)],cream,5);line(d,[(434,339),(526,339)],cream,3)
 elif kind=='botanical':
  # The satirical ingredient buzzwords become a growing botanical study.
  for j in range(3):
   x=292+j*186;y=326;f=ease((t-j*.11)/.63);h=205*f
   if h<1:continue
   pts=[(x+28*math.sin(i/24*1.1+j),y-h*i/24) for i in range(25)]
   line(d,pts,(162,164,111),2)
   for k in range(1,6):
    g=ease((f-k*.095)/.27)
    if g>0:
     xx,yy=pts[min(24,k*4)];leaf(d,xx,yy,-.75 if k%2 else -2.35,48*g,(90+j*12,108+j*8,61))
  drop(d,480,332-34*e,13,(191,142,75))
  ellipse(d,480,379,82,9,outline=(164,137,83),width=1)
 elif kind=='ritual':
  # A tactile basin, falling drops and water ripples embody self-care.
  ellipse(d,480,323,280,42,(158,142,112))
  d.rounded_rectangle((203,236,757,344),radius=38,fill=(193,181,158),outline=(154,140,114),width=2)
  ellipse(d,480,250,255,47,(225,214,191),outline=(153,142,118),width=2)
  ellipse(d,480,258,205,33,(174,178,152))
  for k in range(3):
   f=(t+k*.25)%1;ellipse(d,480,258,14+135*f,4+19*f,outline=(202-round(25*f),206-round(25*f),180-round(23*f)),width=2)
  drop(d,480,104+116*((t*1.9)%1),10,(119,141,126))
  bottle(d,724,167,.53)
 return im.resize((1920,880),Image.Resampling.LANCZOS)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)];g=[];last='[0:v]'
 for i,(kind,a,b) in enumerate(shots,1):
  folder=root/str(i);folder.mkdir()
  for n in range(a,b):frame(kind,n,a,b).save(folder/f'{n-a:04d}.jpg',quality=94,subsampling=0)
  cmd+=['-framerate','20','-i',str(folder/'%04d.jpg')]
  g.append(f'[{i}:v]setpts=PTS-STARTPTS+{a}/(20*TB)[p{i}]')
  dst=f'[v{i}]';g.append(f"{last}[p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a/20})*lt(t,{b/20})'{dst}");last=dst
 g.append(f'[0:a]adelay={delay}:all=1,apad,atrim=duration=48.55[a]')
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','[a]','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','aac','-b:a','192k','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
newlag,newscore=correlation(pcm(out),pcm(source))
assert abs(newlag-2.5)<.025 and newscore>.9,(newlag,newscore)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
s=s.replace('media/price-paradox-v30.mp4','media/price-paradox-v31.mp4').replace('content="director-animation-v30"','content="director-sync-v31"',1);p.write_text(s)
(media/'director-sync-v31.json').write_text(json.dumps({'duration':48.55,'fps':20,'source_audio_lag_before':lag,'audio_delay_ms':delay,'source_audio_lag_after':newlag,'audio_correlation_after':newscore,'new_animation_shots':shots,'note':'Source waveforms correlated; caption timings preserve original cue transcription. Independent human listening/visual review not performed.'},indent=2))
print('V31: original source audio lag before',lag,'after',newlag,'correlation',newscore,'delay ms',delay,'new animated frames',sum(b-a for _,a,b in shots))
