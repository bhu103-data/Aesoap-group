// Shot 01 lives inside the original homepage. No nested document, scroll
// interception, hash rewrite, video playback or site-level animation loop.
function attachReadingRoom() {
  const root = document.getElementById('art-catalogue');
  const hero = root?.querySelector('#ac-home');
  const photo = hero?.querySelector('.r7-frame .ac-concept-scene');
  const copy = hero?.querySelector('.ac-copy');
  const rail = hero?.querySelector('.ac-rail');
  const header = document.querySelector('body > header');
  const chapters = document.getElementById('aesoap-chapters');
  if (!hero || !photo || !copy || !rail || !header || !chapters || !window.ResizeObserver || !CSS.supports('overflow','clip')) return;
  const wide = matchMedia('(min-width:1050px) and (min-height:510px)');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let clean = null, mountedBefore = false;
  function mount() {
    const template = document.getElementById('room-home-template');
    const fragment = template.content.cloneNode(true);
    const pick = sel => fragment.querySelector(sel);
    const layer = pick('#room-layer'), tools = pick('#room-tools');
    const [room,books] = layer.querySelectorAll('canvas');
    const base = room.getContext('2d',{alpha:false}), fg = books.getContext('2d');
    if (!base || !fg) return;
    const aisle = createAisle((w,h) => {
      const tile = document.createElement('canvas');
      tile.width=w; tile.height=h;
      return tile;
    });
    const walk = pick('.rr-play'), still = pick('.rr-still'), menu = pick('details');
    const bar = pick('.rr-progress'), status = pick('[role=status]'), skip = pick('.rr-skip');
    const nodes = [...tools.querySelectorAll('.rr-stops button')];
    const positions = [0,.61,1], chair = positions[1];
    const clamp = (n,min=0,max=1) => Math.max(min,Math.min(max,n));
    const progress = p => p<=chair ? p/(2*chair) : .5+(p-chair)/(2*(1-chair));
    const travel = t => t<=.5 ? t*2*chair : chair+(t-.5)*2*(1-chair);
    const ease = t => t*t*(3-2*t);
    const events = new AbortController();
    function on(el,name,fn) {el.addEventListener(name,fn,{signal:events.signal,passive:true})}
    const track = document.createElement('div');
    track.id='room-track';
    const railHome = document.createComment('Original overview navigation');
    const title = copy.querySelector('h1'), original = title?.textContent;
    const oldScroll = window.scrollY;
    const oldEnd = hero.getBoundingClientRect().bottom + oldScroll;
    const marker = hero.nextElementSibling;
    const following = marker?.getBoundingClientRect().top;
    const previousInert=copy.inert;
    let frozen=false, visible=false, closed=false;
    let width=0, height=0, start=0, span=0, head=0, pos=0, goal=0, side=0, desired=0;
    let raf=0, last=0, journey=null, drag=null, active=-2, was=0, lastDraw='';
    let resumeTo=null;
    let nextResize=0, sizeChanged=true, oldReveal=-1;
    const end = () => start+span;
    const placed = () => span ? travel(clamp((scrollY-start)/span)) : 0;
    const setScroll = y => window.scrollTo({top:Math.max(0,Math.round(y)),behavior:'instant'});
    const scrollAt = p => setScroll(start + progress(p)*span);
    const measure = () => {
      const hdr = Math.ceil(header.getBoundingClientRect().height);
      const available = Math.max(400,innerHeight-hdr);
      const h = Math.min(Math.round(track.clientWidth/.99),available);
      const path = frozen ? 0 : Math.round(clamp(h*1.35,780,1460));
      const size = [track.clientWidth,h,hdr,path,window.devicePixelRatio].join('/');
      if(size===was && !sizeChanged)return;
      was=size; sizeChanged=false; head=hdr; span=path;
      track.style.setProperty('--room-head',head+'px');
      track.style.setProperty('--room-height',h+'px');
      track.style.setProperty('--room-travel',span+'px');
      start=Math.max(0,Math.round(track.getBoundingClientRect().top+scrollY-head));
      width=room.clientWidth; height=room.clientHeight;
      if (!width || !height) return;
      const density=window.devicePixelRatio||1;
      for(const [canvas,ctx,r] of [[room,base,Math.min(2,density,1830/width,1110/height)],[books,fg,Math.min(1,density,860/width,550/height)]]){
        canvas.width=Math.ceil(width*r);canvas.height=Math.ceil(height*r);
        ctx.setTransform(canvas.width/width,0,0,canvas.height/height,0,0);
      }
      lastDraw='';
    };
    function controls(p) {
      const current = positions.findIndex(v=>Math.abs(v-p)<.004);
      if(current!==active){
        active=current;
        nodes.forEach((n,i)=>n.setAttribute('aria-current',String(i===current)));
      }
      const label=journey?'Pause':resumeTo!==null?'Continue':current===2?'Walk back':p>.004?'Continue':'Walk in';
      if(walk.textContent!==label)walk.textContent=label;
      walk.toggleAttribute('data-playing',!!journey);
      const alpha = 1-ease(clamp((p-.015)/.235));
      if(alpha!==oldReveal){
        copy.style.setProperty('--reveal',alpha.toFixed(3));
        layer.style.setProperty('--reveal',alpha.toFixed(3));
        oldReveal=alpha;
      }
      if(alpha===0 && copy.contains(document.activeElement))walk.focus({preventScroll:true});
      if(copy.inert!==(alpha===0))copy.inert=alpha===0;
      bar.style.transform='scaleX('+progress(p)+')';
    }
    function draw(){
      if(!width||!height||!visible||document.hidden||closed)return;
      const moving=!!journey||pos!==goal||side!==desired;
      const key=[pos,side,width,height,frozen,moving].join('/');
      if(lastDraw===key)return;
      lastDraw=key;
      fg.clearRect(0,0,width,height);
      if(frozen){
        const scale=Math.max(width/photo.naturalWidth,height/photo.naturalHeight);
        const w=photo.naturalWidth*scale,h=photo.naturalHeight*scale;
        base.drawImage(photo,(width-w)*.79,(height-h)/2,w,h);
        books.style.filter='none';
      }else{
        const a=aisle.frame(width,height,pos,side);
        a.moving=moving;
        aisle.room(base,photo,a);
        const showBooks=aisle.project(a,-1,0,0,0)[0]>-12 || (a.z<.536 && aisle.project(a,1,0,0,0)[0]<width+12);
        if(showBooks){
          aisle.shelf(fg,a,-1);aisle.shelf(fg,a,1);
          books.style.filter='blur('+(Math.round(aisle.blurFor(a)*2)/2)+'px)';
        }
        books.style.visibility=showBooks?'visible':'hidden';
      }
      controls(frozen?0:pos);
    }
    function pump(){
      if(!raf&&!document.hidden&&visible&&!closed&&!frozen)raf=requestAnimationFrame(step);
    }
    function stop(align=true){
      if(!journey)return;
      resumeTo=journey.to;journey=null;goal=pos;
      if(align && visible && !closed){scrollAt(pos);draw()}
      controls(pos);
    }
    function sleep(){
      stop(false); if(raf)cancelAnimationFrame(raf); raf=last=0;
    }
    function step(now){
      raf=0;
      if(!visible||document.hidden||closed||frozen)return;
      const dt=last?clamp(now-last,1,65):16;
      last=now;
      if(journey){
        // Move the camera locally. Update the real document only when the
        // move ends or the visitor takes control again.
        journey.elapsed+=clamp(now-journey.time,0,80);journey.time=now;
        const t=clamp(journey.elapsed/journey.duration);
        goal=pos=journey.from+(journey.to-journey.from)*ease(t);
        if(t===1){
          goal=pos=journey.to; journey=null;
          status.textContent=pos===1?'By the stone table.':pos===chair?'Beside the reading chair.':'At the entrance.';
          scrollAt(pos);
        }
      }else{
        pos+=(goal-pos)*(1-Math.exp(-dt/75));
        if(Math.abs(goal-pos)<.00025)pos=goal;
      }
      side+=(desired-side)*(1-Math.exp(-dt/(drag?48:96)));
      if(Math.abs(desired-side)<.00035)side=desired;
      draw();
      if(journey||pos!==goal||side!==desired)pump();else last=0;
    }
    function go(to) {
      if(frozen||!visible)return;
      resumeTo=null;
      desired=0; menu.open=false;
      if(Math.abs(pos-to)<.0003){stop();scrollAt(to);pump();return}
      if(scrollY<start-1||scrollY>end()+1)scrollAt(pos);
      journey={from:pos,to,time:performance.now(),elapsed:0,y:scrollY,duration:740+4210*Math.abs(to-pos)};
      controls(pos);pump();
    }
    function readScroll(){
      if(closed)return;
      const y=window.scrollY;
      const next=y>start-height && y<end()+height;
      if(!next){if(visible)sleep();visible=false;return}
      const returned=!visible;
      visible=true;
      if(frozen){if(returned)draw();return}
      if(journey){
        if(Math.abs(y-journey.y)<2)return;
        stop(false);
      }
      if(!returned && goal===pos && Math.abs((y-start)-progress(pos)*span)<.6)return;
      resumeTo=null;goal=placed();
      if(returned||y>end()+2||y<start-2){pos=goal;draw()}
      if(pos!==goal||desired!==side)pump();
    }
    function resize(){
      if(nextResize||closed)return;
      nextResize=requestAnimationFrame(()=>{
        nextResize=0;
        const lastSpan=span,inside=scrollY>=start && scrollY<=end();
        measure();
        if(inside && lastSpan!==span && !frozen)scrollAt(pos);
        readScroll();draw();
      });
    }
    function release(e){
      if(drag&&(!e||e.pointerId===drag.id)){drag=null;layer.removeAttribute('data-dragging')}
    }
    function cleanup(){
      if(closed)return;
      const oldAfter=marker?.getBoundingClientRect().top;
      const below=scrollY>end()+height;
      closed=true;sleep();events.abort();watch.disconnect();
      if(nextResize)cancelAnimationFrame(nextResize);
      copy.inert=previousInert;copy.style.removeProperty('--reveal');
      if(original==='A Library for Women')title.textContent=original;
      railHome.replaceWith(rail);
      layer.remove();tools.remove();
      track.replaceWith(hero);
      root.classList.remove('rr-ready');
      document.body.classList.remove('room-desktop');
      if(below&&marker)setScroll(scrollY+marker.getBoundingClientRect().top-oldAfter);
    }
    const watch=new ResizeObserver(resize);
    try{
      hero.before(track);track.append(hero);
      rail.before(railHome);menu.append(rail);
      if(original==='A Library for Women'){
        const em=document.createElement('em');em.textContent='for Women';
        title.replaceChildren('A Library ',em);
      }
      hero.append(fragment);root.classList.add('rr-ready');document.body.classList.add('room-desktop');
      measure();
      if(!width||!height){cleanup();return}
      // Restored browser scroll positions are already in enhanced coordinates.
      // Preserve an open chapter only after a breakpoint change or direct link.
      const sectionLink=location.hash && !['#intro','#art-catalogue','#ac-home','#site-opening'].includes(location.hash);
      if((mountedBefore || sectionLink) && oldScroll>=oldEnd-1 && marker && Math.abs(scrollY-oldScroll)<2){
        setScroll(scrollY+marker.getBoundingClientRect().top-following);
      }
      mountedBefore=true;
      pos=goal=placed();readScroll();draw();
      // Only a deliberate action in the case study starts the guided walk.
      // Reset the camera too when entering from a later chapter in the page.
      on(hero,'aesoap-start-tour',()=>{
        if (closed || frozen || reduce.matches || document.hidden) return;
        sleep();release();
        pos=goal=side=desired=0;
        scrollAt(0);readScroll();draw();
        walk.focus({preventScroll:true});
        go(1);
      });
      on(walk,'click',()=>journey?stop():go(resumeTo??(pos>.996?0:1)));
      nodes.forEach((n,i)=>on(n,'click',()=>go(positions[i])));
      on(still,'click',()=>{
        sleep();release();frozen=!frozen;side=desired=0;
        track.toggleAttribute('data-still',frozen);
        still.textContent=frozen?'Return to motion':'Still view';
        status.textContent=frozen?'Original still selected.':'Motion enabled.';
        measure();scrollAt(pos);draw();
      });
      on(layer,'pointerdown',e=>{
        if(frozen||e.pointerType==='touch'||e.button!==0||drag)return;
        stop();menu.open=false;
        drag={x:e.clientX,id:e.pointerId,from:side};layer.setPointerCapture(e.pointerId);
        layer.toggleAttribute('data-dragging',true);
      });
      on(layer,'pointermove',e=>{
        if(!drag||e.pointerId!==drag.id)return;
        desired=clamp(drag.from+(drag.x-e.clientX)/(.255*width),-1,1);pump();
      });
      for(const type of ['pointerup','pointercancel','lostpointercapture'])on(layer,type,release);
      on(menu,'toggle',()=>{if(menu.open)stop()});
      on(menu,'click',e=>{
        const link=e.target.closest('a');
        if(!link)return;
        menu.open=false;
        if(link.hash==='#ac-home' && !frozen) setScroll(start);
      });
      on(skip,'click',()=>{stop();chapters.focus({preventScroll:true})});
      on(document,'pointerdown',e=>{
        if(!menu.contains(e.target))menu.open=false;
        if(!walk.contains(e.target))stop();
      });
      on(document,'click',e=>{if(e.target.closest('a'))stop()});
      on(window,'keydown',e=>{
        if(!visible||e.altKey||e.metaKey||e.ctrlKey||frozen||document.querySelector('dialog[open]'))return;
        if(['ArrowUp','ArrowDown','Home','End','PageUp','PageDown','Escape'].includes(e.key))stop();
        if(e.key==='Escape'){menu.open=false;desired=0;pump();return}
        if(!tools.contains(e.target))return;
        if(e.key==='ArrowRight'||e.key==='ArrowLeft')go(e.key==='ArrowRight'?(pos<chair-.004?chair:1):(pos>chair+.004?chair:0));
        if(['a','d','A','D'].includes(e.key)){
          stop();desired=clamp(desired+(e.key.toLowerCase()==='d' ? .25 : -.25),-1,1);pump();
        }
      });
      on(window,'wheel',stop);on(window,'touchstart',e=>{if(!walk.contains(e.target))stop()});
      on(window,'scroll',readScroll);on(window,'resize',resize);
      on(document,'visibilitychange',()=>{if(document.hidden)sleep();else{readScroll();draw();pump()}});
      on(window,'pagehide',sleep);on(window,'pageshow',resize);
      watch.observe(header);watch.observe(track);
      return cleanup;
    }catch(error){cleanup();throw error}
  }
  function sync(){
    const allowed=wide.matches&&!reduce.matches&&!document.body.classList.contains('vdeck-on')&&
      photo.complete&&photo.naturalWidth===1672&&photo.naturalHeight===941;
    if(allowed&&!clean)clean=mount();
    if(!allowed&&clean){clean();clean=null}
  }
  for(const q of [wide,reduce])q.addEventListener('change',sync);
  const presentation=new MutationObserver(sync);
  presentation.observe(document.body,{attributes:true,attributeFilter:['class']});
  photo.addEventListener('load',sync);
  sync();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',attachReadingRoom,{once:true});
else attachReadingRoom();
