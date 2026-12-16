(function(){
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var toastT=null;
var FX={
  toast:function(msg){var t=document.getElementById('toast');t.textContent=msg;t.classList.add('show');clearTimeout(toastT);toastT=setTimeout(function(){t.classList.remove('show')},2400);},
  shake:function(el,cls){if(!el)return;cls=cls||'shake';if(reduce)return;el.classList.remove(cls);void el.offsetWidth;el.classList.add(cls);setTimeout(function(){el.classList.remove(cls)},500);},
  vibrate:function(ms){try{if(navigator.vibrate&&!reduce)navigator.vibrate(ms)}catch(e){}},
  confetti:function(big){
    var cv=document.getElementById('confetti'); if(!cv) return;
    var n=reduce?0:(big?220:120); if(!n) return;
    var ctx=cv.getContext('2d'), W=cv.width=window.innerWidth, H=cv.height=window.innerHeight;
    var cols=['#ffe600','#ff2e93','#00e5ff','#39ff14','#ff9100','#9b4dff'], ps=[];
    for(var i=0;i<n;i++) ps.push({x:W/2+(Math.random()-.5)*W*.3,y:H*.35,vx:(Math.random()-.5)*14,vy:-Math.random()*13-3,s:5+Math.random()*7,c:cols[i%cols.length],r:Math.random()*6,vr:(Math.random()-.5)*.4});
    var t0=performance.now();
    (function frame(t){
      var dt=t-t0; ctx.clearRect(0,0,W,H);
      ps.forEach(function(p){p.vy+=.35;p.x+=p.vx;p.y+=p.vy;p.r+=p.vr;ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.r);ctx.fillStyle=p.c;ctx.fillRect(-p.s/2,-p.s/2,p.s,p.s*.6);ctx.restore();});
      if(dt<3200) requestAnimationFrame(frame); else ctx.clearRect(0,0,W,H);
    })(t0);
  },
  comboPop:function(n){
    var old=document.querySelector('.combo'); if(old) old.remove();
    if(n<2) return;
    var d=document.createElement('div'); d.className='combo'; d.textContent=n+'x COMBO '+(n>=10?'💥':'🔥'); document.body.appendChild(d);
    setTimeout(function(){d.remove()},1300);
  },
  reduced:reduce
};
window.FX=FX;
})();
