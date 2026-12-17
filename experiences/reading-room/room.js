(() => {
  "use strict";

  // The original photograph is the only colour input. The depth texture is
  // a locally authored camera matte of that exact image, not a second view.
  const vertexSource = `
    attribute vec2 a_position;
    varying vec2 v_uv;
    void main(){v_uv=a_position*.5+.5;gl_Position=vec4(a_position,0.,1.);}
  `;
  const fragmentSource = `
    precision highp float;
    varying vec2 v_uv;
    uniform sampler2D u_plate;
    uniform sampler2D u_depth;
    uniform vec2 u_window;
    uniform vec2 u_center;
    uniform float u_progress;

    void main(){
      vec2 base=u_center+(vec2(v_uv.x,1.-v_uv.y)-.5)*u_window;
      vec2 pivot=vec2(.645,.505);
      vec2 st=base;
      float phase=u_progress;
      float direct=.1*phase;               // proportionally bounded dolly
      vec2 translation=vec2(.023,-.004)*phase;
      // Four inverse-projection iterations, each sampling the matte at the
      // corrected coordinate, retain the original contact geometry.
      for(int j=0;j<4;j++){
        float d=texture2D(u_depth,clamp(st,vec2(.001),vec2(.999))).r;
        st=pivot+(base-pivot)*(1.-direct*d)+translation*d;
      }
      gl_FragColor=texture2D(u_plate,clamp(st,vec2(.001),vec2(.999)));
    }
  `;
  const stage = document.getElementById('stage');
  const journey = document.getElementById('journey');
  const canvas = document.getElementById('camera');
  const progressEl = document.getElementById('progress');
  const toggle = document.getElementById('still-toggle');
  const plate = document.getElementById('plate');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let renderer=null, disabled=false, frame=0, shown=false, choice=false;
  let lastProgress=-1, lastWidth=0, lastHeight=0;

  function shader(gl,type,source) {
    const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);
    if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
    return s;
  }
  function texture(gl,image,unit) {
    gl.activeTexture(gl.TEXTURE0+unit);
    const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,image);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    return t;
  }
  function makePipeline(depth) {
    const gl=canvas.getContext('webgl',{alpha:true,antialias:false,depth:false,preserveDrawingBuffer:true,powerPreference:'low-power'});
    if(!gl)throw Error('WebGL is unavailable.');
    const p=gl.createProgram();gl.attachShader(p,shader(gl,gl.VERTEX_SHADER,vertexSource));
    gl.attachShader(p,shader(gl,gl.FRAGMENT_SHADER,fragmentSource));gl.linkProgram(p);
    if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
    gl.useProgram(p);
    const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);
    gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
    const pos=gl.getAttribLocation(p,'a_position');gl.enableVertexAttribArray(pos);
    gl.vertexAttribPointer(pos,2,gl.FLOAT,false,0,0);
    texture(gl,plate,0);texture(gl,depth,1);
    const loc=(n)=>gl.getUniformLocation(p,n);
    gl.uniform1i(loc('u_plate'),0);gl.uniform1i(loc('u_depth'),1);
    const cropped=loc('u_window'), centered=loc('u_center'), t=loc('u_progress');
    return {draw(w,h,progress) {
      const plateAspect=plate.naturalWidth/plate.naturalHeight;
      const aspect=w/h;
      const sx=Math.min(1,aspect/plateAspect)*.972;
      const sy=Math.min(1,plateAspect/aspect)*.972;
      // Match the static poster's subject focus on narrow screens.
      const focus=matchMedia("(max-width: 599px)").matches?.78:.63;
      const x=.5+(focus-.5)*(1-sx);
      gl.viewport(0,0,w,h);
      gl.uniform2f(cropped,sx,sy);gl.uniform2f(centered,x,.5);
      gl.uniform1f(t,progress);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
    }};
  }
  const live=()=>!!renderer&&!disabled&&!reduce.matches&&!choice;
  const clamp=(n)=>Math.max(0,Math.min(1,n));
  function draw(force=false) {
    frame=0;
    if(!live()||document.hidden||(!force&&!shown))return;
    const b=stage.getBoundingClientRect();
    const scale=Math.min(devicePixelRatio,1.5);
    const w=Math.max(1,Math.round(b.width*scale)), h=Math.max(1,Math.round(b.height*scale));
    const distance=Math.max(1,journey.getBoundingClientRect().height-b.height);
    const raw=clamp(-journey.getBoundingClientRect().top/distance);
    const p=Math.round(raw*1000)/1000;
    if(w!==lastWidth||h!==lastHeight){canvas.width=w;canvas.height=h;lastWidth=w;lastHeight=h;force=true;}
    if(force||p!==lastProgress){
      lastProgress=p;
      // Smoothstep only defines acceleration along the authored path; it
      // does not add a running animation or delay native scrolling.
      renderer.draw(w,h,p*p*(3.-2.*p));
      stage.dataset.progress=p.toFixed(3);
      progressEl.style.transform='scaleY('+p+')';
    }
  }
  function queue(){if(live()&&shown&&!document.hidden&&!frame)frame=requestAnimationFrame(()=>draw());}
  function mode(){
    const on=live();const inDialogRange=journey.getBoundingClientRect().bottom>0;
    document.body.classList.toggle('motion-live',on);
    canvas.hidden=!on;
    toggle.hidden=!renderer||disabled||reduce.matches;
    toggle.textContent=choice?'Enable camera':'Still view';
    toggle.setAttribute('aria-pressed',String(choice));
    if(!on){if(frame)cancelAnimationFrame(frame);frame=0;return;}
    if(inDialogRange)draw(true);else queue();
  }
  canvas.addEventListener('webglcontextlost',(event)=>{event.preventDefault();disabled=true;mode();});
  toggle.addEventListener('click',()=>{choice=!choice;mode();});
  reduce.addEventListener('change',mode);
  const observer=new IntersectionObserver(([entry])=>{shown=entry.isIntersecting;if(shown)queue();else if(frame){cancelAnimationFrame(frame);frame=0}});
  observer.observe(stage);
  window.addEventListener('resize',queue,{passive:true});
  window.addEventListener('scroll',queue,{passive:true});
  document.addEventListener('visibilitychange',()=>{
    if(document.hidden&&frame){cancelAnimationFrame(frame);frame=0}
    else queue();
  });
  const depth=new Image();
  depth.src=plate.getAttribute('src').startsWith('data:')?window.AESOAP_DEPTH_IMAGE:'./study-depth.png';
  Promise.all([plate.decode(),depth.decode()]).then(()=>{
    if(reduce.matches){mode();reduce.addEventListener('change',()=>{
      if(!reduce.matches&&!renderer&&!disabled){renderer=makePipeline(depth);mode();}
    }, {once:true});return;}
    renderer=makePipeline(depth);mode();
  }).catch(()=>{disabled=true;mode();});
})();
