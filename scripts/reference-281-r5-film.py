from pathlib import Path
import hashlib,json,subprocess,sys,tempfile
site=Path(sys.argv[1]);m=json.loads(Path(sys.argv[2]).read_text());src=site/m['film'];dst=src.with_name('price-paradox-v281-r5.mp4')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(*a):subprocess.run(['ffmpeg','-v','error','-xerror','-nostdin','-y',*map(str,a)],check=True)
def probe(p,*a):return json.loads(subprocess.check_output(['ffprobe','-v','error',*a,'-of','json',str(p)]))
def packets(p,stream):return probe(p,'-select_streams',stream,'-show_packets','-show_data_hash','sha256','-show_entries','packet=pts_time,data_hash')['packets']
assert m['release']==281 and sha(src)==m['film_sha256']=='b2689ed9081f65e4201abe153f58dae255702f1ae3abf5e18cfe2bb6abf4ef8b'
assert not dst.exists()
with tempfile.TemporaryDirectory() as d:
 w=Path(d)
 run('-i',src,'-map','0:v','-an','-c','copy','-f','segment','-segment_times','37.9','-reset_timestamps','1',w/'s%d.mp4')
 assert len(list(w.glob('s*.mp4')))==2
 run('-i',w/'s1.mp4','-map','0:v','-an','-vf',"eq=gamma=1.08:enable='gte(t,6.95)'",'-frames:v','213','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-profile:v','high','-level:v','4.0','-threads','4',w/'graded.mp4')
 (w/'concat.txt').write_text("file 's0.mp4'\nduration 37.9\nfile 'graded.mp4'\nduration 10.65\n")
 run('-f','concat','-safe','0','-i',w/'concat.txt','-i',src,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',dst)
 a=packets(src,'v');b=packets(dst,'v');pa={round(float(x['pts_time'])*20):x['data_hash'] for x in a};pb={round(float(x['pts_time'])*20):x['data_hash'] for x in b}
 assert len(a)==len(b)==971 and set(pa)==set(pb)==set(range(971))
 for n,f in enumerate((src,dst)):
  run('-threads','4','-i',f,'-map','0:v','-frames:v','758','-f','framemd5',w/f'prefix{n}.md5')
 def hashes(f):return [x.split(',')[-1].strip() for x in f.read_text().splitlines() if x and not x.startswith('#')]
 assert hashes(w/'prefix0.md5')==hashes(w/'prefix1.md5') and len(hashes(w/'prefix0.md5'))==758, 'Preceding decoded footage changed'
 assert [x['data_hash'] for x in packets(src,'a')]==[x['data_hash'] for x in packets(dst,'a')], 'Audio payload changed'
 streams=probe(dst,'-show_streams')['streams'];v=next(s for s in streams if s['codec_type']=='video');au=next(s for s in streams if s['codec_type']=='audio');assert (v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==(1920,1080,'20/1','971')
 assert abs(float(v['duration'])-48.55)<0.001 and abs(float(au['duration'])-48.55)<0.001
 run('-threads','4','-i',dst,'-f','null','-')
 p=site/'index.html';s=p.read_text();assert s.count(m['film'])==3;s=s.replace(m['film'],'media/'+dst.name);p.write_text(s)
 src.unlink()
 r=site/'release.json';meta=json.loads(r.read_text());meta.update(film='media/'+dst.name,film_sha256=sha(dst),source_film_sha256=m['film_sha256'],visual_revision='281-r5',index_sha256=sha(p),frame_count=971,film_duration=48.55,audio_payload_unchanged=True);r.write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta,indent=2))
