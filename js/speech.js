/* "Read to me": reads a lesson aloud with the browser's built-in speechSynthesis.
   No libraries, no keys. Highlights + scrolls to the sentence being read, reads term cards, keeps the screen awake. */
(function(){
var synth=window.speechSynthesis, supported=!!(synth&&window.SpeechSynthesisUtterance);
var RATES=[0.75,1,1.25,1.5,1.75,2];
var ABBR=['mr','mrs','ms','dr','st','vs','c','ca','no','vol','fig','jr','sr','cf','approx'];

var root=null, units=[], wrapped=false, idx=0, st='idle'; /* idle | playing | paused */
var tok=0, ctok=0, cardActive=false, resumeAfter=false, cardTimer=null;
var watch=null, startedAt=0, started=false, retries=0, wake=null, voice=null;

function $(s){return root&&root.querySelector(s)}
function setting(k,d){var s=window.Store&&Store.get().settings; return s&&s[k]!==undefined?s[k]:d}
function saveSetting(k,v){if(window.Store){Store.get().settings[k]=v;Store.save();}}
function rate(){var r=+setting('speechRate',1);return RATES.indexOf(r)>=0?r:1}
function cardsOn(){return setting('speechCards',true)!==false}

/* ---------- sentence splitting + wrapping ---------- */
function isAbbr(t,i){
  var m=/([A-Za-z]+)$/.exec(t.slice(Math.max(0,i-8),i)); if(!m) return false;
  var w=m[1].toLowerCase(); if(w.length===1) return true; return ABBR.indexOf(w)>=0;
}
function sentences(t){
  var out=[], n=t.length, start=0, i=0;
  function push(s,e){
    while(s<e&&/\s/.test(t[s]))s++; while(e>s&&/\s/.test(t[e-1]))e--;
    while(e-s>240){
      var seg=t.slice(s,s+240), k=Math.max(seg.lastIndexOf('; '),seg.lastIndexOf(': '),seg.lastIndexOf(', '));
      if(k<80) k=seg.lastIndexOf(' '); if(k<20) break;
      out.push([s,s+k+1]); s=s+k+1; while(s<e&&/\s/.test(t[s]))s++;
    }
    if(e>s) out.push([s,e]);
  }
  while(i<n){
    var c=t[i];
    if(c==='.'||c==='!'||c==='?'||c==='\u2026'){
      var j=i+1; while(j<n&&/[.!?"'\u201d\u2019)\]]/.test(t[j])) j++;
      if((j>=n||/\s/.test(t[j]))&&!(c==='.'&&j===i+1&&isAbbr(t,i))){push(start,j);start=j;}
      i=j; continue;
    }
    i++;
  }
  push(start,n);
  return out;
}
function textNodes(el){
  var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
    var p=n.parentNode; return (p&&p.closest&&p.closest('svg'))?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}}), a=[], n;
  while((n=w.nextNode())) a.push(n);
  return a;
}
function wrapBlock(el,out){
  var nodes=textNodes(el), raw='', offs=[];
  nodes.forEach(function(n){offs.push(raw.length);raw+=n.nodeValue;});
  var sens=sentences(raw), base=out.length;
  sens.forEach(function(){out.push({pieces:[],text:'',block:el});});
  nodes.forEach(function(n,k){
    var ns=offs[k], ne=ns+n.nodeValue.length, frag=document.createDocumentFragment(), p=ns, any=false;
    sens.forEach(function(se,si){
      var s=Math.max(se[0],ns), e=Math.min(se[1],ne); if(e<=s) return;
      if(s>p) frag.appendChild(document.createTextNode(raw.slice(p,s)));
      var sp=document.createElement('span'); sp.className='sent'; sp.textContent=raw.slice(s,e);
      frag.appendChild(sp); out[base+si].pieces.push(sp); out[base+si].text+=raw.slice(s,e); p=e; any=true;
    });
    if(!any) return;
    if(p<ne) frag.appendChild(document.createTextNode(raw.slice(p,ne)));
    n.parentNode.replaceChild(frag,n);
  });
}
function build(){
  if(wrapped) return; wrapped=true; units=[];
  var blocks=[].filter.call(root.querySelectorAll('.lesson-head h1, .readtext h2, .readtext p, .readtext li'),function(b){return !b.closest('.termcard')});
  blocks.forEach(function(b){wrapBlock(b,units)});
  units=units.filter(function(u){return u.pieces.length&&/[A-Za-z0-9]/.test(u.text)});
  units.forEach(function(u,i){u.pieces.forEach(function(p){p.setAttribute('data-i',i)})});
}

/* ---------- speaking ---------- */
function pickVoice(){
  if(voice||!synth.getVoices) return voice;
  var vs=synth.getVoices()||[]; if(!vs.length) return null;
  var en=vs.filter(function(v){return /^en[-_]/i.test(v.lang)});
  voice=en.filter(function(v){return /^en[-_]US/i.test(v.lang)&&v.localService})[0]||en.filter(function(v){return /^en[-_]US/i.test(v.lang)})[0]||en[0]||null;
  return voice;
}
if(supported&&synth.addEventListener) synth.addEventListener('voiceschanged',function(){voice=null;});
function utter(text,onend,onstart){
  var u=new SpeechSynthesisUtterance(text.replace(/\s+/g,' ').replace(/[\u2014\u2013]/g,', '));
  u.rate=rate(); u.lang='en-US'; var v=pickVoice(); if(v){u.voice=v;u.lang=v.lang;}
  u.onstart=onstart||null; u.onend=function(){onend(false)}; u.onerror=function(e){onend(e&&e.error!=='canceled'&&e.error!=='interrupted'?true:'cancel')};
  return u;
}
function say(u){
  var busy=synth.speaking||synth.pending;
  if(busy){synth.cancel(); var t=tok,c=ctok; setTimeout(function(){if(t===tok&&c===ctok) synth.speak(u);},50);}
  else synth.speak(u);
}
function stopWatch(){if(watch){clearInterval(watch);watch=null}}
function speakCurrent(){
  if(st!=='playing') return;
  if(idx>=units.length){finish();return;}
  var my=++tok; started=false; startedAt=Date.now(); highlight();
  say(utter(units[idx].text,function(bad){
    if(my!==tok||bad==='cancel') return;
    idx++; retries=0; speakCurrent();
  },function(){if(my===tok)started=true;}));
  stopWatch();
  watch=setInterval(function(){ /* some browsers drop onend/onstart: don't hang */
    if(st!=='playing'||cardActive) return;
    var age=Date.now()-startedAt;
    if(!started&&age>3500){ if(retries++<2){synth.cancel();speakCurrent();} else {idx++;retries=0;speakCurrent();} }
    else if(started&&age>1500&&!synth.speaking&&!synth.pending){idx++;retries=0;speakCurrent();}
  },1000);
}
function highlight(){
  if(!root) return;
  [].forEach.call(root.querySelectorAll('.sent.on'),function(e){e.classList.remove('on')});
  var u=units[idx]; if(!u) {ui();return;}
  u.pieces.forEach(function(p){p.classList.add('on')});
  var det=u.block.closest('details'); if(det&&!det.open) det.open=true;
  var r=u.pieces[0].getBoundingClientRect(), H=window.innerHeight;
  if(r.top<150||r.bottom>H-110) u.pieces[0].scrollIntoView({behavior:window.FX&&FX.reduced?'auto':'smooth',block:'center'});
  ui();
}
function ui(){
  if(!root) return; var r=$('#reader'); if(!r) return;
  r.className='reader '+(st==='idle'?'idle':'active');
  var pp=$('.rd-pp'); if(pp){pp.textContent=st==='playing'?'⏸':'▶️';pp.setAttribute('aria-label',st==='playing'?'Pause':'Play');}
  var s=$('.rd-stat'); if(s) s.textContent=st==='idle'?'':'Sentence '+Math.min(idx+1,units.length)+' of '+units.length;
}
function lock(on){
  try{
    if(on&&'wakeLock' in navigator&&!wake&&document.visibilityState==='visible'){
      navigator.wakeLock.request('screen').then(function(l){wake=l;l.addEventListener('release',function(){if(wake===l)wake=null});},function(){});
    } else if(!on&&wake){var l=wake;wake=null;l.release().catch(function(){});}
  }catch(e){}
}
function finish(){
  stopWatch(); tok++; st='idle'; idx=0; lock(false);
  [].forEach.call(root.querySelectorAll('.sent.on'),function(e){e.classList.remove('on')});
  ui(); if(window.FX) FX.toast('Lesson finished! 🎉');
}

var Speech={
  supported:supported,
  attach:function(el){
    Speech.stop(); root=el; units=[]; wrapped=false; idx=0; st='idle';
    var r=$('#reader'); if(!r) return;
    if(!supported){r.innerHTML='<span class="muted">Read-to-me isn\'t supported in this browser.</span>';return;}
    var sel=$('.rd-rate'); sel.value=String(rate());
    var cb=$('.rd-cards'); cb.checked=cardsOn();
    r.addEventListener('click',function(e){
      var b=e.target.closest('button'); if(!b) return;
      if(b.classList.contains('rd-start')) Speech.start();
      else if(b.classList.contains('rd-pp')) Speech.toggle();
      else if(b.classList.contains('rd-prev')) Speech.skip(-1);
      else if(b.classList.contains('rd-next')) Speech.skip(1);
      else if(b.classList.contains('rd-x')) Speech.stop();
    });
    sel.addEventListener('change',function(){saveSetting('speechRate',+sel.value); if(st==='playing') speakCurrent();});
    cb.addEventListener('change',function(){saveSetting('speechCards',cb.checked); if(!cb.checked&&cardActive) Speech.cancelCard();});
    ui();
  },
  start:function(){
    if(!supported||!root) return; build();
    if(!units.length) return;
    idx=0; st='playing'; lock(true); speakCurrent();
  },
  toggle:function(){
    if(st==='playing'){tok++;stopWatch();synth.cancel();st='paused';lock(false);ui();}
    else if(st==='paused'){st='playing';lock(true);speakCurrent();}
  },
  skip:function(d){
    if(st==='idle'||!units.length) return;
    idx=Math.max(0,Math.min(units.length-1,idx+d));
    if(cardActive) Speech.cancelCard(true);
    if(st==='playing'){tok++;retries=0;speakCurrent();} else highlight();
  },
  stop:function(){
    tok++; ctok++; cardActive=false; resumeAfter=false; stopWatch(); clearTimeout(cardTimer);
    if(supported) try{synth.cancel()}catch(e){}
    lock(false); st='idle'; idx=0;
    if(root){[].forEach.call(root.querySelectorAll('.sent.on'),function(e){e.classList.remove('on')}); ui();}
  },
  /* ----- term cards ----- */
  cardText:function(t){
    function c(s){return String(s||'').replace(/\[\[[a-z0-9_\-]+\|([^\]]+)\]\]/gi,'$1').replace(/\*\*/g,'')}
    var p=[c(t.name)+'.']; if(t.onFinal) p.push('This is on the final.');
    [['What it is',t.what],['Who',t.who],['Why it happened',t.why],['How it ended',t.outcome],['Why it matters for the test',t.whyItMatters]].forEach(function(r){if(r[1]) p.push(r[0]+': '+c(r[1]).replace(/[.!?]*$/,'.'))});
    return p.join(' ');
  },
  card:function(text){
    if(!supported) return;
    var was=st==='playing'||resumeAfter; if(!was&&!cardsOn()) return;
    if(st==='playing'){tok++;stopWatch();} /* hold the lesson */
    resumeAfter=was; cardActive=true; clearTimeout(cardTimer);
    var my=++ctok; if(synth.speaking||synth.pending) synth.cancel();
    var u=utter(text,function(bad){
      if(my!==ctok||bad==='cancel') return;
      cardActive=false; if(resumeAfter){resumeAfter=false;speakCurrent();}
    });
    setTimeout(function(){if(my===ctok) synth.speak(u);},synth.speaking?50:0);
  },
  /* closing a card: stop its voice, then go back to the lesson (unless another card opens right away) */
  cancelCard:function(noResume){
    if(!cardActive) return;
    ctok++; cardActive=false; try{synth.cancel()}catch(e){}
    if(noResume){resumeAfter=false;return;}
    clearTimeout(cardTimer);
    cardTimer=setTimeout(function(){if(!cardActive&&resumeAfter){resumeAfter=false;speakCurrent();}},150);
  }
};
window.Speech=Speech;

/* leave the page = stop talking; screen coming back on = take the wake lock again */
window.addEventListener('pagehide',function(){Speech.stop()});
window.addEventListener('beforeunload',function(){if(supported)try{synth.cancel()}catch(e){}});
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&st==='playing') lock(true);});
})();
