from pathlib import Path
import sys,subprocess,tempfile,json,math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v31.mp4';out=media/'price-paradox-v32.mp4'
assert s.count('media/price-paradox-v31.mp4')==3 and 'director-sync-v31' in s
# Keep the established visual motifs and synced caption master. Extend visual
# coverage only where a legacy text card or an early/late cut interrupts the story.
# Use the original V31 illustration functions without executing its render.
import ast
tree=ast.parse(Path(__file__).with_name('director_sync_v31.py').read_text())
names={'W','H','ink','Y','grain','BG'}
# Copy only assignments for the visual palette, backdrop, and pure render helpers.
selected=[]
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ('backdrop','ease','line','ellipse','bottle','drop','leaf','frame'):selected.append(node)
 if isinstance(node,ast.Assign):
  flat=[]
  for target in node.targets:
   flat += [t.id for t in ast.walk(target) if isinstance(t,ast.Name)]
  if any(n in names for n in flat):selected.append(node)
# The V31 palette uses separate semicolon-delimited assignments; retain all.
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in {'olive','gold','amber','paper','cream','dark','rng'} for t in node.targets):selected.append(node)
exec(compile(ast.Module(body=selected,type_ignores=[]),'<visual-library>','exec'),globals())
# New opening: a tactile bar on stone, light and shadow establish the object.
# No titles, invented labels or explanatory words in picture.
YY,XX=np.mgrid[0:440,0:960]
def stone(light_x):
 l=np.clip(1-np.sqrt(((XX-light_x)/800)**2+((YY-120)/460)**2),0,1)
 base=np.array([128,112,88])+l[:,:,None]*np.array([110,108,100])
 tex=0.8*np.sin(XX*.11+YY*.17)+.55*np.cos(XX*.39-YY*.23)
 return Image.fromarray(np.uint8(np.clip(base+tex[:,:,None]+grain[:,:,None],0,255)),'RGB')
def opening(n):
 e=ease(n/108);im=stone(295+150*e);x=474+int(22*e);y=245
 shadow=Image.new('RGBA',(960,440));d=ImageDraw.Draw(shadow)
 d.ellipse((x-138,y-8,x+164,y+76),fill=(45,37,25,110));shadow=shadow.filter(ImageFilter.GaussianBlur(17))
 im=Image.alpha_composite(im.convert('RGBA'),shadow);d=ImageDraw.Draw(im)
 # Layered edge and inset highlight give the unbranded soap physical depth.
 d.rounded_rectangle((x-132,y-68,x+132,y+54),radius=28,fill=(142,111,65),outline=(119,92,54),width=1)
 d.rounded_rectangle((x-132,y-82,x+132,y+36),radius=29,fill=(224,200,148),outline=(174,150,100),width=2)
 for k in range(17):
  d.rounded_rectangle((x-130+k,y-80+k,x+130-k,y+34-k),radius=max(9,27-k),outline=(min(250,229+k),min(235,208+k),min(210,158+k)),width=1)
 d.arc((x-102,y-62,x+102,y+19),185,342,fill=(245,227,190),width=2)
 return im.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
def question(n):
 t=ease((n-211)/36);im=stone(405+60*t);d=ImageDraw.Draw(im)
 ellipse(d,475,351,220,22,(130,109,79));bottle(d,430,228,1.02)
 for k in range(5):
  y=341-k*20;d.rounded_rectangle((598,y-9,680,y+8),radius=7,fill=(177,137,77),outline=(121,89,44),width=1)
  ellipse(d,639,y-8,41,9,(223,188,125),(146,110,61))
 # The movement decelerates into a deliberate pause for the question.
 return im.resize((1920,880),Image.Resampling.LANCZOS)
def closeup(n):
 t=ease((n-668)/28);im=stone(350+120*t);d=ImageDraw.Draw(im);ellipse(d,480,357,173,18,(133,112,86));bottle(d,480,224,1.13+.03*t)
 return im.resize((1920,880),Image.Resampling.LANCZOS)
# Three-act structure: setup (0–10.55), development (10.55–37.9),
# naming payoff (37.9–48.55). Preserve the punchline and original end card.
# Preserve V30's actual matcha/HYROX inserts (frames 297–337), which V31's
# audience overlay had only touched up to 286. Shift the question boundary
# and let the ritual unfold only from the actual self-care cue.
shots=[
 ('opening',0,109),('question',211,248),('audience',248,297),
 ('distinctive',416,438),('social-hold',549,557),
 ('botanical',557,668),('niche',668,697),('ritual',697,758),
]
# Get social end-frame to hold through the brief pause without a legacy text flash.
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);hold=root/'social.jpg'
 subprocess.run(['ffmpeg','-v','error','-y','-ss','27.4','-i',str(base),'-frames:v','1','-vf','crop=1920:880:0:0',str(hold)],check=True)
 social=Image.open(hold).convert('RGB')
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)]
 # Preserve lower subtitle band from frame 50 onwards; remove text remnants
 # during the silent opening only.
 g=["[0:v]drawbox=x=0:y=880:w=iw:h=200:color=0x171713:t=fill:enable='lt(t,2.5)'[start]"];last='[start]'
 for i,(kind,a,b) in enumerate(shots,1):
  folder=root/str(i);folder.mkdir()
  for n in range(a,b):
   if kind=='opening':im=opening(n)
   elif kind=='question':im=question(n)
   elif kind=='niche':im=closeup(n)
   elif kind=='social-hold':im=social
   elif kind=='distinctive':im=frame(kind, min(415,n),337,416)
   elif kind=='audience':im=frame(kind,n,248,297)
   else:im=frame(kind,n,a,b)
   im.save(folder/f'{n-a:04d}.jpg',quality=94,subsampling=0)
  cmd+=['-framerate','20','-i',str(folder/'%04d.jpg')]
  g.append(f'[{i}:v]setpts=PTS-STARTPTS+{a}/(20*TB)[p{i}]')
  dst=f'[v{i}]';g.append(f"{last}[p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a/20})*lt(t,{b/20})'{dst}");last=dst
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def audio_hash(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert audio_hash(base)==audio_hash(out)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (info['width'],info['height'],int(info['nb_frames']))==(1920,1080,971) and abs(float(info['duration'])-48.55)<.05
s=s.replace('media/price-paradox-v31.mp4','media/price-paradox-v32.mp4').replace('content="director-sync-v31"','content="cinematic-structure-v32"',1);p.write_text(s)
(media/'cinematic-structure-v32.json').write_text(json.dumps({'acts':[{'name':'Setup','frames':[0,211]},{'name':'Escalation','frames':[211,758]},{'name':'Naming payoff','frames':[758,971]}],'additional_picture_edits':shots,'audio_md5':audio_hash(out).decode(),'captions':'V30 28 cues, corrected V31 audio; caption area preserved','review':'Decoded frames and contact sheet review, not independent continuous listening or subjective audience review'},indent=2))
print('V32: visual opening, cue-driven continuous development, intentional naming payoff, unchanged synchronized audio and caption region.')
