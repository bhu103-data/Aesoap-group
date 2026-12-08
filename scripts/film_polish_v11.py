from pathlib import Path
import sys,subprocess
site=Path(sys.argv[1]).resolve()
p=site/'index.html';s=p.read_text()
media=site/'media'; old=media/'price-paradox-v10.mp4'; original=media/'6f95781b3108587fccd4.mp4'; new=media/'price-paradox-v11.mp4'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(old),'-i',str(original),'-filter_complex','[1:a]adeclip=w=55:o=75:a=8:t=10,volume=-6dB,alimiter=limit=0.79:level=false,afade=t=in:st=0:d=0.12,afade=t=out:st=43.35:d=0.18,adelay=2500:all=1,apad=whole_dur=48.55,atrim=duration=48.55[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',str(new)],check=True)
def picture_hash(f):
 return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:v','-c:v','copy','-f','md5','-']).strip()
assert picture_hash(old)==picture_hash(new)
def patch(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b,1)
patch("video.src='media/price-paradox-v10.mp4'","video.src='media/price-paradox-v11.mp4'")
patch("actions.append(replay,full,originalLink,status);host.append(video,actions);", """const chapters=el('div','v11-chapters');chapters.setAttribute('role','group');chapters.setAttribute('aria-label','Film chapters');const cues=[[0,'Opening'],[8.5,'Price & audience'],[26.5,'Social identity'],[46.05,'Closing']];const chapterButtons=cues.map(([time,label])=>{const b=el('button','',label);b.type='button';b.setAttribute('aria-label','Seek to '+label+' at '+time+' seconds');b.onclick=()=>{const offset=video.dataset.fallback?-2.5:0;video.currentTime=Math.max(0,Math.min(video.duration||48.55,time+offset));};chapters.append(b);return b});function markChapter(){const time=video.currentTime+(video.dataset.fallback?2.5:0);let active=0;cues.forEach(([start],i)=>{if(time>=start-.1)active=i});chapterButtons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===active)))}video.addEventListener('timeupdate',markChapter);video.addEventListener('loadedmetadata',markChapter);markChapter();actions.append(replay,full,originalLink,status);host.append(video,chapters,actions);""")
patch(" · Film Edition V10</title>"," · Film Edition V11</title>")
css='''<style id="film-polish-v11">#vdeck .vd-main.film .vd-film{grid-template-rows:minmax(0,1fr) auto auto;gap:7px}#vdeck .v11-chapters{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}#vdeck .v11-chapters button{color:#ded3bf;background:none;border:0;border-top:2px solid #746f60;text-align:left;padding:7px 0;font-size:clamp(11px,1vw,15px);line-height:1.2}#vdeck .v11-chapters button[aria-pressed=true]{border-color:#d6b587;color:#fff5df}#vdeck .v11-chapters button:focus-visible{outline:2px solid #d6b587;outline-offset:2px}@media(max-height:740px){#vdeck .v11-chapters button{padding:4px 0}#vdeck .vd-main.film .vd-film{gap:4px}}</style>'''
patch('</body>',css+'</body>')
p.write_text(s)
print('V11 audio restoration; picture stream unchanged:',picture_hash(new).decode())
