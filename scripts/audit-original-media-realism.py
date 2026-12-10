from pathlib import Path
import hashlib,json,subprocess,tarfile,io
from PIL import Image,ImageOps,ImageDraw
archive=list(Path('deployed-artifact').glob('*.tar'))
assert len(archive)==1,archive
out=Path('realism-evidence');out.mkdir(exist_ok=True)
records=[];tiles=[]
with tarfile.open(archive[0]) as tar:
 for m in tar:
  if not m.isfile():continue
  name=m.name.removeprefix('./')
  if not name.startswith('media/'):continue
  suffix=Path(name).suffix.lower()
  if suffix not in {'.jpg','.jpeg','.png','.webp','.gif','.avif','.mp4','.webm','.mov','.m4v'}:continue
  data=tar.extractfile(m).read()
  record={'file':name,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
  try:
   if suffix in {'.mp4','.webm','.mov','.m4v'}:
    f=out/('_source'+suffix)
    f.write_bytes(data)
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)]))
    v=next(x for x in meta['streams'] if x['codec_type']=='video')
    duration=float(v.get('duration') or meta['format'].get('duration') or 0)
    record.update(kind='video',width=v['width'],height=v['height'],duration=duration,frame_rate=v.get('avg_frame_rate'),codec=v.get('codec_name'))
    for fraction in [.12,.32,.52,.72,.88]:
     t=duration*fraction
     raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(f),'-frames:v','1','-vf','scale=360:220:force_original_aspect_ratio=decrease','-f','image2pipe','-vcodec','png','-'])
     if raw:tiles.append((name+' @ %.2fs'%t,Image.open(io.BytesIO(raw)).convert('RGB')))
    f.unlink()
   else:
    with Image.open(io.BytesIO(data)) as im:
     n=getattr(im,'n_frames',1)
     record.update(kind='image',width=im.width,height=im.height,frames=n)
     for idx in sorted(set([0,n//2,n-1])) if n>1 else [0]:
      im.seek(idx)
      preview=ImageOps.contain(im.convert('RGB'),(360,220))
      tiles.append((name+(' frame '+str(idx) if n>1 else ''),preview.copy()))
  except Exception as e:
   record['error']=str(e)
  records.append(record)
assert records and tiles
for index in range(0,len(tiles),24):
 batch=tiles[index:index+24]
 sheet=Image.new('RGB',(4*380,((len(batch)+3)//4)*252),'#1b1b18')
 draw=ImageDraw.Draw(sheet)
 for i,(label,img) in enumerate(batch):
  x=i%4*380;y=i//4*252
  sheet.paste(img,(x+(380-img.width)//2,y+(220-img.height)//2))
  for j in range(0,min(len(label),116),58):
   draw.text((x+8,y+222+(j//58)*13),label[j:j+58],fill='#ffffff')
 sheet.save(out/f'original-media-{index//24+1:03d}.jpg',quality=90)
by_sha={}
for r in records:by_sha.setdefault(r['sha256'],[]).append(r['file'])
report={'source_run':48599041075,'files':records,'duplicates':[v for v in by_sha.values() if len(v)>1],'sheets':(len(tiles)+23)//24,'scope':'Existing published source media only. Actual footage and still image suitability requires visual review; no generated or paid assets.'}
(out/'inventory.json').write_text(json.dumps(report,indent=2))
print('Actual existing media:',len(records),'preview sheets:',report['sheets'],'videos:',sum(r.get('kind')=='video' for r in records),'animated images:',sum(r.get('frames',1)>1 for r in records))
