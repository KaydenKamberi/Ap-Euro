/* All sounds synthesized with the Web Audio API. No audio files. */
(function(){
var ctx=null, unlocked=false, muted=false, master=null, themeTimer=null, themeStep=0;
function ensure(){
  if(muted||!unlocked) return null;
  if(!ctx){var AC=window.AudioContext||window.webkitAudioContext; if(!AC) return null; try{ctx=new AC();}catch(e){return null;} master=ctx.createGain(); master.gain.value=.35; master.connect(ctx.destination);}
  if(ctx.state==='suspended') ctx.resume();
  return ctx;
}
function tone(freq,dur,type,vol,delay,slideTo){
  var c=ensure(); if(!c) return;
  var t=c.currentTime+(delay||0), o=c.createOscillator(), g=c.createGain();
  o.type=type||'square'; o.frequency.setValueAtTime(freq,t);
  if(slideTo) o.frequency.exponentialRampToValueAtTime(slideTo,t+dur);
  g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(vol||.3,t+.012); g.gain.exponentialRampToValueAtTime(0.0001,t+dur);
  o.connect(g); g.connect(master); o.start(t); o.stop(t+dur+.03);
}
function noise(dur,vol,delay,hp){
  var c=ensure(); if(!c) return;
  var t=c.currentTime+(delay||0), len=Math.floor(c.sampleRate*dur), buf=c.createBuffer(1,len,c.sampleRate), d=buf.getChannelData(0);
  for(var i=0;i<len;i++) d[i]=(Math.random()*2-1)*(1-i/len);
  var s=c.createBufferSource(); s.buffer=buf; var g=c.createGain(); g.gain.value=vol||.3;
  var f=c.createBiquadFilter(); f.type='bandpass'; f.frequency.value=hp||1200;
  s.connect(f); f.connect(g); g.connect(master); s.start(t);
}
var A={
  isMuted:function(){return muted},
  setMuted:function(m){muted=!!m; if(muted) A.stopTheme();},
  unlock:function(){unlocked=true;ensure()},
  tap:function(){tone(660,.07,'square',.18)},
  swoosh:function(){noise(.22,.25,0,900); tone(300,.2,'sine',.08,0,900)},
  ding:function(combo){var n=Math.min(Math.max(combo||1,1),12); var f=523.25*Math.pow(2,(n-1)*2/12); tone(f,.14,'triangle',.35); tone(f*2,.2,'sine',.18,.07)},
  buzz:function(){tone(150,.32,'sawtooth',.3,0,90); tone(110,.32,'square',.15,0,70)},
  hit:function(){noise(.18,.45,0,500); tone(220,.18,'square',.3,0,60)},
  levelUp:function(){[523,659,784,1047].forEach(function(f,i){tone(f,.16,'square',.25,i*.1)}); tone(1319,.4,'triangle',.3,.4)},
  fanfare:function(){[523,523,523,659,784,659,784,1047].forEach(function(f,i){tone(f,.18,'square',.28,i*.13)}); tone(1047,.6,'triangle',.3,1.1);tone(1319,.6,'triangle',.25,1.1)},
  defeat:function(){[392,330,262,196].forEach(function(f,i){tone(f,.28,'sawtooth',.25,i*.2)})},
  bossDown:function(){noise(.6,.5,0,300);[880,660,440,220,110].forEach(function(f,i){tone(f,.2,'square',.3,i*.1)}); A.fanfare()},
  startTheme:function(){
    if(muted||themeTimer) return;
    var bass=[110,110,131,110,98,98,123,98], lead=[440,0,523,0,659,523,0,440,392,0,494,0,587,494,0,392];
    themeStep=0;
    themeTimer=setInterval(function(){
      if(muted){return;}
      var s=themeStep++, b=bass[Math.floor(s/2)%bass.length];
      if(s%2===0) tone(b,.2,'sawtooth',.14);
      var l=lead[s%lead.length]; if(l) tone(l,.14,'square',.07);
      if(s%4===0) noise(.05,.12,0,3000);
    },170);
  },
  stopTheme:function(){if(themeTimer){clearInterval(themeTimer);themeTimer=null}}
};
window.Sound=A;
document.addEventListener('visibilitychange',function(){if(document.hidden)A.stopTheme()});
})();
