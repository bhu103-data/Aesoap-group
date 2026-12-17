(() => {
  "use strict";
  const stage = document.getElementById('stage');
  const journey = document.getElementById('journey');
  const label = document.getElementById('shot-tag');
  const title = document.getElementById('shot-title');
  const description = document.getElementById('shot-description');
  const track = document.getElementById('camera-progress');
  const toggle = document.getElementById('room-mode');
  const links = [...document.querySelectorAll('[data-beat]')];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const shots = [
    ['01 / 门前','循光入室','穿过木格与竹影，推开这一室暖光。'],
    ['02 / 案上','案上的琥珀','视线落到瓶身：光穿过琥珀玻璃，停在石面上。'],
    ['03 / 窗边','留一页给自己','抬眼见窗，坐下来读一会儿。']
  ];
  let staticChoice = false, visible = false, frame = 0, beat = -1, ox = 0, oy = 0;
  const prior = Object.create(null);
  const clamp = x => Math.max(0,Math.min(1,x));
  const curve = (lo,hi,v) => {const t=clamp((v-lo)/(hi-lo));return t*t*(3-2*t)};
  const live = () => !reduced.matches && !staticChoice;
  function set(key,val){
    if(prior[key]!==val){prior[key]=val;stage.style.setProperty(key,val)}
  }
  function render(){
    frame=0;
    if(!live() || document.hidden)return;
    const bounds = journey.getBoundingClientRect();
    const distance = Math.max(1,bounds.height-stage.getBoundingClientRect().height);
    const p=clamp(-bounds.top/distance);
    // A camera move is continuous and reversible, independent of wheel rate.
    set('--open',curve(0,.42,p).toFixed(3));
    set('--push',curve(0,.57,p).toFixed(3));
    set('--turn',curve(.60,1,p).toFixed(3));
    set('--close',(curve(.24,.48,p)*(1-curve(.60,.76,p))).toFixed(3));
    set('--book',curve(.68,.94,p).toFixed(3));
    set('--ox',ox.toFixed(1)+'px');
    set('--oy',oy.toFixed(1)+'px');
    const progress=p.toFixed(3);
    if(prior.progress!==progress){
      prior.progress=progress;
      track.style.transform='scaleY('+progress+')';
      stage.dataset.progress=progress;
    }
    const next = p < .34 ? 0 : (p < .75 ? 1 : 2);
    if(next===beat)return;
    beat=next;
    stage.dataset.beat=String(beat+1);
    [label.textContent,title.textContent,description.textContent] = shots[beat];
    links.forEach((link,i) => {
      if(i===beat) link.setAttribute('aria-current','step');
      else link.removeAttribute('aria-current');
    });
  }
  function queue(){
    if(visible && live() && !document.hidden && !frame)frame=requestAnimationFrame(render);
  }
  function enter(){
    document.body.classList.toggle('room-live',live());
    toggle.hidden = reduced.matches;
    toggle.setAttribute('aria-pressed',String(staticChoice));
    toggle.textContent=staticChoice ? '恢复滚动镜头' : '静态阅读';
    if(!live()){
      if(frame)cancelAnimationFrame(frame);
      frame=0;ox=0;oy=0;
      return;
    }
    // On layout or preference changes, render once even before observer dispatch.
    render();
  }
  const observer=new IntersectionObserver(entries=>{
    visible=entries[0].isIntersecting;
    stage.dataset.cameraVisible=String(visible);
    if(visible)queue();
    else if(frame){cancelAnimationFrame(frame);frame=0}
  });
  observer.observe(journey);
  window.addEventListener('scroll',queue,{passive:true});
  window.addEventListener('resize',queue,{passive:true});
  document.addEventListener('visibilitychange',()=>{stage.dataset.cameraVisible=String(visible&&!document.hidden);if(document.hidden&&frame){cancelAnimationFrame(frame);frame=0}else queue()});
  const mouse=matchMedia('(pointer:fine) and (hover:hover)');
  stage.addEventListener('pointermove',e=>{
    if(!mouse.matches || e.pointerType!=='mouse' || !live())return;
    const r=stage.getBoundingClientRect();
    ox=(clamp((e.clientX-r.left)/r.width)-.5)*26;
    oy=(clamp((e.clientY-r.top)/r.height)-.5)*16;
    queue();
  },{passive:true});
  stage.addEventListener('pointerleave',()=>{ox=0;oy=0;queue()},{passive:true});
  reduced.addEventListener('change',enter);
  toggle.addEventListener('click',()=>{
    const current=beat;
    staticChoice=!staticChoice;
    enter();
    if(staticChoice && current>=0)document.getElementById('still-'+(current+1)).scrollIntoView({block:'start',behavior:'instant'});
    else if(current>=0)document.getElementById('shot-'+(current+1)).scrollIntoView({block:'start',behavior:'instant'});
  });
  enter();
})();
