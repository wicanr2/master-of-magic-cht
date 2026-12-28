"use strict";
const play = document.querySelector("#play"), keys = document.querySelector("#keys");
window.momRead = key => {
  try { return localStorage.getItem("mom."+key) || ""; } catch { return ""; }
};
window.momStore = (key,value) => {
  try { localStorage.setItem("mom."+key,value);return true; }
  catch { alert("無法保存資料，請檢查瀏覽器儲存空間。");return false; }
};

// Keep the touch targets aligned with the canvas, including letterboxing.
function placeKeys(){
  const canvas = document.querySelector("canvas");
  if (!canvas) return;
  const r = canvas.getBoundingClientRect();
  keys.style.top = Math.max(0,r.top)+"px";
  keys.style.right = Math.max(0,innerWidth-r.right+4)+"px";
}
keys.onclick = e => {
  const code=e.target.dataset.code;
  if (!code) return;
  const canvas=document.querySelector("canvas");
  const send = type => canvas.dispatchEvent(new KeyboardEvent(type,{key:code,code,bubbles:true}));
  send("keydown");setTimeout(()=>send("keyup"),110);
};
window.addEventListener("resize",()=>setTimeout(placeKeys,300));
window.addEventListener("contextmenu",e=>e.preventDefault());
// Capture before the engine's touch handler so a tap is never fired twice.
let finger=null;
function mouse(target,type,point,button=0){
  target.dispatchEvent(new MouseEvent(type,{clientX:point.clientX,clientY:point.clientY,
    button,buttons:type==="mouseup"?0:button===2?2:1,bubbles:true,cancelable:true}));
}
function touch(e){
  if (e.target.tagName!=="CANVAS") return;
  e.preventDefault(); e.stopImmediatePropagation();
  if (e.type==="touchstart" && !finger) {
    const start=e.changedTouches[0];
    finger={start,at:performance.now(),drag:false};
    mouse(e.target,"mousemove",start);
    return;
  }
  if (!finger) return;
  const {start,at}=finger;
  const t=[...e.changedTouches].find(v=>v.identifier===start.identifier);
  if (!t) return;
  if(e.type==="touchmove"){
    if (!finger.drag && Math.hypot(t.clientX-start.clientX,t.clientY-start.clientY)>12) {
      finger.drag=true; mouse(e.target,"mousedown",start);
    }
    if(finger.drag) mouse(e.target,"mousemove",t);
    return;
  }
  if(finger.drag) mouse(e.target,"mouseup",t);
  else if(e.type==="touchend"){
    const button=performance.now()-at>=660?2:0;
    mouse(e.target,"mousedown",start,button);
    setTimeout(()=>mouse(e.target,"mouseup",start,button),110);
  }
  finger=null;
}
for(const name of ["touchstart","touchmove","touchend","touchcancel"])
  window.addEventListener(name,touch,{capture:true,passive:false});

async function boot(){
  const go=new Go();
  go.argv=["magic","-skipintro"];
  const res=await fetch("magic.wasm");
  if (!res.ok) throw Error(res.status);
  const streaming = WebAssembly.instantiateStreaming &&
    res.headers.get("Content-Type")?.split(";")[0].trim() === "application/wasm";
  const {instance}=streaming
    ? await WebAssembly.instantiateStreaming(res,go.importObject)
    : await WebAssembly.instantiate(await res.arrayBuffer(),go.importObject);
  play.disabled=false;play.textContent="進入遊戲";
  play.onclick=async()=>{
    play.disabled=true;
    play.textContent="正在啟動遊戲…";
    await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
    document.querySelector("#start").remove();
    keys.hidden=false;
    setTimeout(placeKeys,1000);
    go.run(instance).then(()=>location.reload()).catch(err=>alert(String(err)));
  };
}
boot().catch(err=>{play.textContent="載入失敗，請重新整理";console.error(err);});
