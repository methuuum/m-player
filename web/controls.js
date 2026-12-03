'use strict';
// Playback-control visibility policy. The same controller is exercised in Node tests.
function createControlVisibility({render, schedule=setTimeout, cancel=clearTimeout, delay=3000}) {
  let locked=true, fullscreen=false, eligible=false, held=false, timer=null;
  const auto=()=>eligible&&(fullscreen||!locked);
  function clear(){if(timer!==null){cancel(timer);timer=null}}
  function wake(){
    clear();render({hidden:false,floating:auto()&&!fullscreen,fullscreen,locked});
    if(auto()&&!held)timer=schedule(()=>{timer=null;if(auto()&&!held)render({hidden:true,floating:!fullscreen,fullscreen,locked})},delay);
  }
  return {
    configure(next){let changed=false;for(const [key,value] of Object.entries(next)){
      if(key==='locked'&&locked!==value){locked=value;changed=true}
      if(key==='fullscreen'&&fullscreen!==value){fullscreen=value;changed=true}
      if(key==='eligible'&&eligible!==value){eligible=value;changed=true}
      if(key==='held'&&held!==value){held=value;changed=true}
    }if(changed)wake()},
    wake,
    dispose:clear
  };
}
if(typeof module!=='undefined'&&module.exports)module.exports={createControlVisibility};
if(typeof document!=='undefined'){
  const bar=document.querySelector('.playerbar'),main=bar.parentElement,screen=document.getElementById('stage');
  const speed=document.getElementById('speedBtn'),button=document.createElement('button');
  button.id='controlLock';button.type='button';button.className='icon control-lock';speed.after(button);
  const glyphs={
    locked:'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><path d="M12 14v3"/>',
    unlocked:'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0"/><path d="M12 14v3"/>'
  };
  let locked=true;
  try{locked=localStorage.getItem('mplayer:controlsLocked')!=='false'}catch{}
  let pointerHeld=false, keyboardMode=false;
  const controller=createControlVisibility({render(state){
    main.classList.toggle('controls-floating',state.floating);
    bar.classList.toggle('controls-hidden',state.hidden);
    screen.classList.toggle('controls-idle',state.fullscreen&&state.hidden);
    // Hidden controls cannot accidentally receive focus. Reveal them on keyboard activity.
    bar.inert=state.hidden;
    if(state.hidden){
      document.getElementById('preview').style.display='none';
    }
  }});
  function updateButton(){
    button.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true">'+glyphs[locked?'locked':'unlocked']+'</svg>';
    button.title=locked?'Unlock controls (auto-hide after 3 seconds)':'Lock controls (always visible)';
    button.setAttribute('aria-label',button.title);
    button.setAttribute('aria-pressed',String(locked));button.classList.toggle('on',locked);
  }
  function sync(){
    const fs=document.fullscreenElement===screen;
    // A cross-origin embed owns its cursor and controls. Keep windowed controls accessible.
    const eligible=fs|| (screen.classList.contains('loaded')&&!screen.classList.contains('embedded'));
    const held=pointerHeld||(keyboardMode&&bar.contains(document.activeElement));
    controller.configure({locked,fullscreen:fs,eligible,held});
  }
  button.addEventListener('click',()=>{locked=!locked;try{localStorage.setItem('mplayer:controlsLocked',String(locked))}catch{}updateButton();sync();controller.wake()});
  document.addEventListener('fullscreenchange',()=>{
    const fs=document.fullscreenElement===screen;
    if(fs)screen.append(bar);else if(bar.parentElement!==main)main.append(bar);
    pointerHeld=false;keyboardMode=false;sync();controller.wake();
  });
  document.addEventListener('pointermove',()=>{keyboardMode=false;sync();controller.wake()},{passive:true});
  document.addEventListener('pointerdown',event=>{keyboardMode=false;pointerHeld=bar.contains(event.target);sync();controller.wake()},{passive:true});
  function endPointer(){pointerHeld=false;sync();controller.wake()}
  window.addEventListener('pointerup',endPointer,{passive:true});
  window.addEventListener('pointercancel',endPointer,{passive:true});
  window.addEventListener('blur',endPointer);
  document.addEventListener('keydown',()=>{keyboardMode=true;sync();controller.wake()},true);
  bar.addEventListener('focusin',sync);bar.addEventListener('focusout',()=>queueMicrotask(sync));
  new MutationObserver(sync).observe(screen,{attributes:true,attributeFilter:['class']});
  updateButton();sync();controller.wake();
}
