/* Quiz engine: chapter quizzes, Mini Boss and Final Boss, with pause/resume. */
(function(){
var GOAL=90, COLORS=['#ffc2d9','#bfe9ff','#cdf7b5','#ffe08a','#e2c6ff','#ffd2a8'], LET='ABCDEFGH';
var run=null, root=null;
function $(s,el){return (el||document).querySelector(s)}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function range(n){var a=[];for(var i=0;i<n;i++)a.push(i);return a}
function perm(n){return Data.shuffle(range(n))}
function chLabel(id){var m=Data.meta(id);return 'Ch '+id+(m&&m.short?' · '+m.short:'')}
function app(){return document.getElementById('app')}
function fmtPct(p){return (Math.round(p*10)/10)+'%'}

var Quiz={
  /* ---------- intro screen ---------- */
  intro:function(kind,chId){
    Quiz.leave();
    var key=kind==='chapter'?'quiz-'+chId:kind, boss=kind!=='chapter', built, title, blurb, ch=chId?Data.chapter(chId):null;
    if(kind==='chapter'){ if(!ch){app().innerHTML='<div class="screen panel errbox">That chapter is not available.</div>';return;} built=Data.buildQuiz(chId); title='Chapter '+chId+' Quiz'; blurb='All of this chapter\'s questions, plus a few from earlier chapters (fewer the further back they are).'; }
    else { built=Data.buildBoss(kind); title=kind==='final'?'FINAL BOSS':'MINI BOSS'; blurb=kind==='final'?'130 questions: 30 from Chapter 21 and 10 from each of Chapters 11–20. New random questions every run.':'30 quick questions: 10 from Chapter 21 and 2 from each of Chapters 11–20.'; }
    var saved=Store.getSaved(key), savedOK=saved&&saved.items&&saved.items.length&&saved.idx<saved.items.length;
    var h='<div class="screen"><div class="panel"><div class="chnum">'+(boss?'⚔️ BOSS BATTLE':'📝 CHAPTER QUIZ')+'</div><h1 style="margin:4px 0 8px;font-size:30px">'+title+'</h1><p>'+blurb+'</p>'+
      '<p><b>'+built.items.length+' questions</b> this run.</p>';
    if(built.missing>0) h+='<p class="pill hot">⚠ '+built.missing+' questions missing (a chapter has too few or failed to load)</p>';
    if(!built.items.length){app().innerHTML=h+'<p>No questions available yet.</p><a class="btn" href="#/home">Home</a></div></div>';return;}
    h+='<div class="row">';
    if(savedOK) h+='<button class="btn green block" id="resume">▶ Resume saved run (question '+(saved.idx+1)+' of '+saved.items.length+')</button>';
    h+='<button class="btn pink block" id="start">'+(savedOK?'🔄 Start a fresh run':'🚀 Start')+'</button><a class="btn dark block" href="#/home">Back</a></div></div></div>';
    app().innerHTML=h;
    $('#start').onclick=function(){Sound.unlock();Sound.tap();Quiz.begin(key,kind,title,built.items,chId);};
    var r=$('#resume'); if(r) r.onclick=function(){Sound.unlock();Sound.tap();Quiz.resume(key);};
  },
  begin:function(key,kind,title,items,chId){
    run={key:key,kind:kind,title:title,boss:kind!=='chapter',chId:chId||null,items:items.map(function(it){
      var q=it.q; return {ch:it.ch,id:q.id,perm:perm(q.type==='mc'?q.options.length:q.pairs.length)};
    }),idx:0,results:[],combo:0,bestCombo:0};
    Quiz.save(); if(run.boss) Sound.startTheme(); Quiz.render();
  },
  resume:function(key){
    var s=Store.getSaved(key); if(!s) return Quiz.intro('chapter',0);
    var items=s.items.filter(function(it){return Data.getQ(it.ch,it.id)});
    run={key:key,kind:s.kind,title:s.title,boss:s.kind!=='chapter',chId:s.chId||null,items:items,idx:Math.min(s.idx,items.length),results:s.results||[],combo:s.combo||0,bestCombo:s.bestCombo||0};
    if(run.idx>=run.items.length) return Quiz.finish();
    if(run.boss) Sound.startTheme(); Quiz.render();
  },
  save:function(){ if(!run) return; Store.setSaved(run.key,{kind:run.kind,title:run.title,chId:run.chId,items:run.items,idx:run.idx,results:run.results,combo:run.combo,bestCombo:run.bestCombo}); },
  leave:function(){Sound.stopTheme(); run=null; var c=document.querySelector('.combo'); if(c)c.remove();},

  /* ---------- question screen ---------- */
  render:function(){
    if(!run) return;
    var it=run.items[run.idx], q=Data.getQ(it.ch,it.id), total=run.items.length, correct=run.results.filter(function(r){return r.ok}).length;
    var h='<div class="screen" id="qscreen"><div class="qtop"><span>'+esc(run.title)+' · Q '+(run.idx+1)+'/'+total+'</span><span id="comboTxt">'+(run.combo>1?run.combo+'x COMBO 🔥':'')+'</span><a class="btn small dark" href="#/home" id="pauseBtn">⏸ Pause</a></div>'+
      '<div class="qbar"><i style="width:'+(run.idx/total*100)+'%"></i></div>';
    if(run.boss){
      var hp=Math.max(0,100-correct/total*100);
      h+='<div class="bossbox"><div class="bossface" id="bossface">'+Pixel.svg(run.kind==='final'?'skull':'guillotine',44)+'</div><div class="bosshp"><div class="lbl">'+(run.kind==='final'?'FINAL BOSS':'MINI BOSS')+' HP · '+Math.round(hp)+'%</div><div class="hpbar"><i id="hpfill" style="width:'+hp+'%"></i></div></div></div>';
    }
    h+='<div class="qcard" id="qcard"><div class="qchip">'+esc(chLabel(it.ch))+(q.topic?' · 🎯 ON THE FINAL':'')+'</div><div class="qprompt">'+esc(q.prompt)+'</div><div id="qbody"></div><div id="fb"></div><div id="nextwrap"></div></div></div>';
    app().innerHTML=h;
    if(q.type==='mc') Quiz.renderMC(q,it); else Quiz.renderMatch(q,it);
    window.scrollTo(0,0);
  },
  renderMC:function(q,it){
    var body=$('#qbody'), done=false;
    body.innerHTML=it.perm.map(function(oi,k){return '<button class="opt" data-k="'+k+'"><b>'+LET[k]+'</b><span>'+esc(q.options[oi])+'</span></button>'}).join('');
    body.onclick=function(e){
      var b=e.target.closest('.opt'); if(!b||done) return; done=true;
      var k=+b.getAttribute('data-k'), ok=it.perm[k]===q.answer, right=it.perm.indexOf(q.answer);
      body.querySelectorAll('.opt').forEach(function(o){o.disabled=true; var kk=+o.getAttribute('data-k'); if(kk===right)o.classList.add('right'); else if(kk===k)o.classList.add('wrong'); else o.classList.add('dim');});
      Quiz.answered(q,it,ok,q.options[q.answer]);
    };
  },
  renderMatch:function(q,it){
    var body=$('#qbody'), pairs={}, sel=null, done=false, n=q.pairs.length;
    function paint(){
      var h='<div class="mhint">Tap an item on the left, then tap its match on the right. Tap a matched item to undo.</div><div class="match"><div>';
      q.pairs.forEach(function(p,i){var pk=pairs[i]; h+='<button class="mitem'+(sel===i?' sel':'')+(pk!==undefined?' paired':'')+'" data-l="'+i+'" style="'+(pk!==undefined?'--mc:'+COLORS[i%COLORS.length]:'')+'">'+esc(p[0])+(pk!==undefined?'<span class="mk">'+(i+1)+'</span>':'')+'</button><div style="height:8px"></div>';});
      h+='</div><div>';
      it.perm.forEach(function(ri,k){var li=null;for(var l in pairs)if(pairs[l]===k)li=+l; h+='<button class="mitem'+(li!==null?' paired':'')+'" data-r="'+k+'" style="'+(li!==null?'--mc:'+COLORS[li%COLORS.length]:'')+'">'+esc(q.pairs[ri][1])+(li!==null?'<span class="mk">'+(li+1)+'</span>':'')+'</button><div style="height:8px"></div>';});
      h+='</div></div><button class="btn pink block" id="chk" '+(Object.keys(pairs).length===n?'':'disabled')+'>✅ Check my matches</button>';
      body.innerHTML=h;
    }
    paint();
    body.onclick=function(e){
      if(done) return;
      var l=e.target.closest('[data-l]'), r=e.target.closest('[data-r]'), c=e.target.closest('#chk');
      if(c){
        done=true; var good=0, lines=[];
        body.querySelectorAll('[data-l]').forEach(function(el){var i=+el.getAttribute('data-l'); var ok=it.perm[pairs[i]]===i; if(ok)good++; el.classList.add(ok?'right':'wrong');});
        body.querySelectorAll('[data-r]').forEach(function(el){var k=+el.getAttribute('data-r'); var li=null;for(var x in pairs)if(pairs[x]===k)li=+x; el.classList.add(it.perm[k]===li?'right':'wrong');});
        body.querySelectorAll('button').forEach(function(b){b.disabled=true});
        q.pairs.forEach(function(p){lines.push(esc(p[0])+' → <b>'+esc(p[1])+'</b>')});
        Quiz.answered(q,it,good===n,null,'<br><b>Correct matches:</b><br>'+lines.join('<br>'));
        return;
      }
      if(l){var i=+l.getAttribute('data-l'); if(pairs[i]!==undefined){delete pairs[i];sel=i;} else sel=(sel===i?null:i); Sound.tap(); paint(); return;}
      if(r){var k=+r.getAttribute('data-r'), cur=null; for(var x in pairs) if(pairs[x]===k) cur=+x;
        if(cur!==null){delete pairs[cur]; sel=cur;} else if(sel!==null){pairs[sel]=k; sel=null;}
        Sound.tap(); paint();}
    };
  },
  answered:function(q,it,ok,correctText,extraHtml){
    var total=run.items.length;
    run.results.push({ch:it.ch,id:q.id,ok:ok}); run.idx++;
    var firstAnswer=run.results.length===1; if(firstAnswer){var st=Store.touchStreak(); if(st.count>1) FX.toast('🔥 '+st.count+'-day streak!');}
    if(ok){run.combo++; if(run.combo>run.bestCombo)run.bestCombo=run.combo; Sound.ding(run.combo); FX.comboPop(run.combo); var ct=$('#comboTxt'); if(ct)ct.textContent=run.combo>1?run.combo+'x COMBO 🔥':'';
      if(run.boss){Sound.hit(); FX.shake($('#bossface'),'hit'); FX.shake($('#qscreen'),'screenshake'); var cor=run.results.filter(function(r){return r.ok}).length; var hp=Math.max(0,100-cor/total*100); var f=$('#hpfill'); if(f)f.style.width=hp+'%'; var lb=$('.bosshp .lbl'); if(lb)lb.textContent=(run.kind==='final'?'FINAL BOSS':'MINI BOSS')+' HP · '+Math.round(hp)+'%';}
      FX.vibrate(15);
    } else {run.combo=0; Sound.buzz(); FX.shake($('#qcard')); FX.vibrate([60,40,60]); var ct2=$('#comboTxt'); if(ct2)ct2.textContent='';}
    Quiz.save();
    var fb=$('#fb');
    fb.innerHTML='<div class="expl '+(ok?'':'bad')+'"><strong class="'+(ok?'ok':'no')+'">'+(ok?'✅ Correct!':'❌ Not quite.')+'</strong> '+(!ok&&correctText?'The answer is <b>'+esc(correctText)+'</b>. ':'')+esc(q.explanation||'')+(extraHtml||'')+'</div>';
    var last=run.idx>=total;
    $('#nextwrap').innerHTML='<button class="btn '+(last?'green':'cyan')+' block" id="nextBtn" style="margin-top:12px">'+(last?'🏁 See results':'Next →')+'</button>';
    var nb=$('#nextBtn'); nb.onclick=function(){Sound.tap(); if(last)Quiz.finish(); else Quiz.render();}; nb.scrollIntoView({block:'nearest',behavior:FX.reduced?'auto':'smooth'});
  },

  /* ---------- results ---------- */
  finish:function(){
    if(!run) return;
    Sound.stopTheme();
    var total=run.results.length, correct=run.results.filter(function(r){return r.ok}).length, complete=run.idx>=run.items.length;
    var pct=total?Math.round(correct/total*1000)/10:0, by={}, missed=[];
    run.results.forEach(function(r){var b=by[r.ch]||(by[r.ch]=[0,0]); b[1]++; if(r.ok)b[0]++; else missed.push(r);});
    Object.keys(by).forEach(function(ch){Store.addStats(ch,by[ch][0],by[ch][1])});
    var isBest=false;
    if(complete&&run.boss) Store.addRun({type:run.kind,date:new Date().toISOString(),pct:pct,correct:correct,total:total,by:by});
    if(complete&&!run.boss&&run.chId){isBest=!(Store.get().quizBest[run.chId]>=pct)&&pct>0; Store.setBest(run.chId,pct);}
    if(run.bestCombo>Store.get().bestCombo){Store.get().bestCombo=run.bestCombo;}
    Store.setSaved(run.key,null); Store.save();
    var r=run; run=null;
    var win=pct>=GOAL, hpLeft=Math.round(100-pct);
    var h='<div class="screen"><div class="panel" style="text-align:center">';
    if(r.boss) h+='<h2 style="font-size:30px;color:'+(win?'var(--green)':'var(--orange)')+'">'+(complete?(win?'🏆 BOSS DEFEATED!':'💀 THE BOSS SURVIVES'):'Run ended early')+'</h2><div class="bossbox" style="justify-content:center"><div class="bossface'+(win?'':'')+'">'+Pixel.svg(win?'trophy':'skull',44)+'</div></div>'+(win?'':'<p class="muted">Boss has '+hpLeft+'% HP left. Get to 90% to finish it.</p>');
    else h+='<h2 style="font-size:28px">'+(complete?'Quiz complete!':'Quiz ended early')+'</h2>';
    h+='<div class="result-big">'+fmtPct(pct)+'</div><p>'+correct+' of '+total+' correct · best combo '+r.bestCombo+'x'+(isBest?' · <b style="color:var(--yellow)">NEW BEST!</b>':'')+'</p>'+
      '<p class="muted">'+(pct>=90?'Absolutely cracked. Keep it there.':pct>=75?'Solid. A few more reps and you are at 90.':'Rough one, but this is exactly how you learn it. Check what you missed below.')+'</p></div>';
    var chs=Object.keys(by).map(Number).sort(function(a,b){return by[a][0]/by[a][1]-by[b][0]/by[b][1]});
    if(chs.length>1||!r.boss) h+='<div class="panel"><h3>By chapter</h3>'+chs.map(function(c){var p=by[c];return '<div class="bd"><span>'+esc(chLabel(c))+'</span><b>'+p[0]+'/'+p[1]+' · '+Math.round(p[0]/p[1]*100)+'%</b></div>'}).join('')+'</div>';
    if(r.boss) h+=window.App.weakHtml();
    if(missed.length){
      h+='<details class="panel"><summary style="font-weight:900;cursor:pointer">📖 Review the '+missed.length+' you missed</summary>'+missed.map(function(m){var q=Data.getQ(m.ch,m.id); if(!q)return '';
        var ans=q.type==='mc'?esc(q.options[q.answer]):q.pairs.map(function(p){return esc(p[0])+' → '+esc(p[1])}).join('<br>');
        return '<div class="bd" style="display:block"><div class="muted">'+esc(chLabel(m.ch))+'</div><b>'+esc(q.prompt)+'</b><div>✔ '+ans+'</div><div class="muted">'+esc(q.explanation)+'</div></div>'}).join('')+'</details>';
    }
    h+='<div class="row"><a class="btn pink" style="flex:1" href="#/'+(r.boss?'boss/'+r.kind:'quiz/'+r.chId)+'">🔁 Go again</a><a class="btn dark" style="flex:1" href="#/home">🏠 Home</a></div></div>';
    app().innerHTML=h;
    if(complete){ if(win||pct>=90){Sound.fanfare();FX.confetti(true);} else if(isBest){Sound.levelUp();FX.confetti();} else {Sound.levelUp();FX.confetti();} if(r.boss&&win)setTimeout(Sound.bossDown,800); }
    window.scrollTo(0,0);
  },
  active:function(){return !!run}
};
window.Quiz=Quiz;
})();
