from pathlib import Path
import sys,re,json,subprocess,tempfile
site=Path(sys.argv[1]).resolve()
p=site/'index.html'; s=p.read_text()
def patch(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
# Preserve the original film and the existing animation asset. Only the film gets a new edit.
source=site/'media/6f95781b3108587fccd4.mp4'
photo=site/'media/retailer-v7-5.jpg'
out=site/'media/price-paradox-v10.mp4'
poster=site/'media/price-paradox-v10.jpg'
assert source.is_file() and photo.is_file()
def ff(*args):
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_threads','2','-filter_complex_threads','2',*map(str,args)],check=True)
with tempfile.TemporaryDirectory() as td:
 t=Path(td)
 serif='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
 sans='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 assert Path(serif).is_file() and Path(sans).is_file()
 def card(path,ending=False):
  # Full product photography, not a generated or cropped replacement.
  title='More than soap.' if ending else 'The price paradox.'
  sub='Design. Experience. Identity.' if ending else 'An independent student film'
  top='AESOP / THE EVERYDAY' if ending else 'AESOP / OBJECT & RITUAL'
  f=('[1:v]scale=410:430:force_original_aspect_ratio=decrease,'
     'pad=410:430:(ow-iw)/2:(oh-ih)/2:color=white[photo];'
     '[0:v][photo]overlay=520:55,'
     f"drawtext=fontfile={sans}:text='{top}':fontsize=19:fontcolor=0x78634b:x=55:y=78,"
     f"drawtext=fontfile={serif}:text='{title}':fontsize=44:fontcolor=0x262820:x=55:y=212,"
     f"drawtext=fontfile={sans}:text='{sub}':fontsize=20:fontcolor=0x55594e:x=56:y=277,"
     f"drawtext=fontfile={sans}:text='CREATOR SATIRE  /  NOT AN OFFICIAL CAMPAIGN':fontsize=12:fontcolor=0x55594e:x=56:y=460,setsar=1,format=yuv420p")
  ff('-f','lavfi','-i','color=c=0xf5f1e8:s=960x540:r=20','-loop','1','-framerate','20','-i',photo,'-filter_complex',f,'-t','2.5','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18',path)
 card(t/'open.mp4');card(t/'close.mp4',True)
 ff('-i',t/'open.mp4','-frames:v','1','-q:v','3',poster)
 # Preserve original pictures and captions; retain soundtrack, reduce its peak, no new music.
 ff('-i',t/'open.mp4','-i',source,'-i',t/'close.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo',
    '-filter_complex','[0:v]setsar=1[v0];[1:v]setsar=1,format=yuv420p[v1];[2:v]setsar=1[v2];[v0][v1][v2]concat=n=3:v=1:a=0[v];[3:a]atrim=duration=2.5,asetpts=PTS-STARTPTS[a0];[1:a]aresample=44100,volume=-3dB,alimiter=limit=0.84:level=false,afade=t=in:st=0:d=0.12,afade=t=out:st=43.35:d=0.18,apad=whole_dur=43.55,atrim=duration=43.55,asetpts=PTS-STARTPTS[a1];[3:a]atrim=duration=2.5,asetpts=PTS-STARTPTS[a2];[a0][a1][a2]concat=n=3:v=0:a=1[a]',
    '-map','[v]','-map','[a]','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-pix_fmt','yuv420p','-r','20','-c:a','aac','-b:a','160k','-movflags','+faststart',out)
# Keep stable legacy scene identifiers for styling; only visible page numbering changes.
m=re.search(r'const slides=(\[.*?\]), \$=id',s,re.S); assert m
before=json.loads(m.group(1)); assert len(before)==19
slides=[dict(x,legacyScene=i+1) for i,x in enumerate(before) if x['kind']!='morph']
assert len(slides)==18
# Redistribute 35 seconds inside Beier's original four minutes.
adds={'intro':5,'compare':5,'retail':5,'parody':15,'value':5}
t=0
for i,d in enumerate(slides):
 if i<7: d['dur']+=adds.get(d['src'],0)
 d['start']=t;t+=d['dur'];d['k']=re.sub(r'^\d+',f'{i+1:02d}',d['k'])
assert t==720 and slides[7]['start']==240
s=s[:m.start(1)]+json.dumps(slides,ensure_ascii=False)+s[m.end(1):]
patch("main.dataset.scene=String(index+1);root.dataset.tone=([0,1,4,5,8,14,18].includes(index)?'dark':'light')","main.dataset.scene=String(d.legacyScene);root.dataset.tone=([0,1,4,5,8,14,18].includes(d.legacyScene-1)?'dark':'light')")
s=s.replace("index<8?", "index<7?").replace("index<13?", "index<12?")
patch("index===17?document.querySelectorAll", "d.legacyScene===18?document.querySelectorAll")
patch("const go=el('button','vd-flag-go','Watch the transformation  →');go.onclick=()=>move(1);","const go=el('button','vd-flag-go','Watch the film  →');go.onclick=()=>move(slides.findIndex(x=>x.kind==='film')-index);")
a=s.index("else if(d.kind==='film'){"); b=s.index("else if(d.kind==='compare')",a)
s=s[:a]+"""else if(d.kind==='film'){const host=el('div','vd-film');const original=$('story'),video=el('video');video.controls=true;video.playsInline=true;video.preload='metadata';video.poster='media/price-paradox-v10.jpg';video.src='media/price-paradox-v10.mp4';video.setAttribute('aria-label','The price paradox — edited original English-captioned film');const actions=el('div','v10-film-actions'),replay=el('button','','Replay'),full=el('button','','Full screen'),originalLink=el('a','','Original film ↗'),status=el('span','v10-film-status','48.55 s · Original English captions');originalLink.href='media/6f95781b3108587fccd4.mp4';originalLink.target='_blank';originalLink.rel='noopener noreferrer';replay.onclick=()=>{video.currentTime=0;video.play().catch(()=>{status.textContent='Press Play to begin.'})};full.onclick=async()=>{try{if(video.requestFullscreen)await video.requestFullscreen();else if(video.webkitEnterFullscreen)video.webkitEnterFullscreen();else status.textContent='Use the video player full-screen control.'}catch(e){status.textContent='Use the video player full-screen control.'}};video.addEventListener('error',()=>{if(!video.dataset.fallback){video.dataset.fallback='1';video.src=originalLink.href;video.poster=original.poster;status.textContent='Original film fallback · 43.55 s';video.load()}else status.textContent='Film unavailable. Open the original film link.'});actions.append(replay,full,originalLink,status);host.append(video,actions);main.append(host);copy.append(el('p','vd-source','Creator satire · original English captions · not verified brand history or pricing.'),el('p','v9-film-cue','Packaging → Identity → Ritual'))}
"""+s[b:]
# Remove the animation page from the projected deck and hide its old entry in full-site mode.
patch('href="#transformation" id="hero-watch"','href="#parody" id="hero-watch"')
patch('Watch soap become Aesop','Watch the original film')
patch("$('hero-watch').addEventListener('click',()=>{set(0);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)start()});","")
# Existing archive remains intact; no edits to the animation frames or MP4.
patch(' · Editorial V9</title>',' · Film Edition V10</title>')
css='''<style id="film-first-v10">
#transformation{display:none!important}
#vdeck .vd-main.film .vd-film{display:grid;grid-template-rows:minmax(0,1fr) auto;gap:10px;min-height:0}
#vdeck .vd-main.film .vd-film video{display:block;width:100%;height:100%;min-height:0;object-fit:contain;background:#171915}
#vdeck .v10-film-actions{display:flex;align-items:center;gap:clamp(10px,1.5vw,24px);flex-wrap:wrap;color:#e5dcc8;font-size:13px;min-height:32px}
#vdeck .v10-film-actions button,#vdeck .v10-film-actions a{border:1px solid #a99e89;color:#e5dcc8;background:transparent;padding:6px 10px;text-decoration:none;font:inherit}
#vdeck .v10-film-status{margin-left:auto}
#vdeck .vd-main.film .vd-copy{min-height:0}#vdeck .vd-main.film .vd-source{font-size:clamp(11px,1vw,15px)}
@media(max-height:740px){#vdeck .v10-film-actions{gap:6px;font-size:11px}#vdeck .v10-film-actions button,#vdeck .v10-film-actions a{padding:4px 7px}}
</style>'''
patch('</body>',css+'</body>')
p.write_text(s)
print('V10: 18 scenes, 720 seconds, 4-minute original segment; original film and animation assets retained')
