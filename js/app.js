/* Router, home screen, settings. */
(function(){
var GOAL=90;
function $(s,el){return (el||document).querySelector(s)}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function app(){return document.getElementById('app')}
function chName(id){var m=Data.meta(id);return 'Ch '+id+(m?' · '+(m.short||m.title):'')}
function histColor(p){return p>=90?'#39ff14':p>=75?'#ffe600':p>=60?'#ff9100':'#ff6b6b'}

var App={
  weakHtml:function(){
    var seed=(Data.config.weakSeed)||[17,14,16,19], weak=Store.weakChapters(seed,Data.loadedIds());
    if(!weak.length) return '';
    var anySeed=weak.some(function(w){return w.seeded});
    return '<div class="panel"><h2>💪 Keep pushing!</h2><p class="muted" style="margin-top:0">These are the chapters you\'re messing up on'+(anySeed?' (starting list from your unit tests; your boss runs will replace it)':'')+'.</p>'+
      weak.map(function(w){return '<div class="weakrow"><div><b>'+esc(chName(w.ch))+'</b><br><span class="muted">'+(w.acc===null?'Lower unit-test score':'Accuracy so far: '+Math.round(w.acc*100)+'%')+'</span></div><div class="row"><a class="btn small cyan" href="#/lesson/'+w.ch+'">📖 Review</a><a class="btn small pink" href="#/quiz/'+w.ch+'">📝 Quiz</a></div></div>'}).join('')+'</div>';
  },
  chCard:function(m,archived){
    var ch=Data.chapter(m.id);
    if(!ch) return '<div class="chcard errbox"><div class="chbody"><div class="chnum">CHAPTER '+m.id+'</div><div class="chtitle">'+esc(m.title||'')+'</div><p class="muted">This chapter couldn\'t load, so it\'s skipped. Everything else still works.</p></div></div>';
    var lp=Lesson.progress(ch), seen=Store.termsSeen(m.id), best=Store.get().quizBest[m.id];
    return '<div class="chcard'+(m.priority==='top'?' top':'')+'"><div class="chicon">'+Pixel.svg(m.icon||'book',44)+'</div><div class="chbody">'+
      '<div class="chnum">CHAPTER '+m.id+'</div><h3 class="chtitle">'+esc(m.title)+'</h3>'+
      (m.priorityLabel?'<span class="pill '+(m.priority==='top'?'hot':m.priority==='high'?'o':'y')+'">'+esc(m.priorityLabel)+'</span>':'')+
      '<span class="pill">📖 '+lp+'% read</span><span class="pill g">🔎 '+seen+'/'+ch.terms.length+' terms</span>'+(best!==undefined?'<span class="pill y">🏅 best '+Math.round(best)+'%</span>':'')+
      '<div class="mini-bar"><i style="width:'+lp+'%"></i></div>'+
      '<div class="row"><a class="btn small cyan" href="#/lesson/'+m.id+'">📖 Lesson</a>'+(archived?'':'<a class="btn small pink" href="#/quiz/'+m.id+'">📝 Quiz</a>')+
      '<button class="btn small dark" data-arch="'+m.id+'">'+(archived?'♻ Un-archive':'🗄 Archive')+'</button></div></div></div>';
  },
  home:function(){
    var avg=Store.average(), runs=Store.get().runs, st=Store.get().streak, today=Store.today();
    var streakOn=st.count>0&&st.last&&(st.last===today||Math.round((new Date(today+'T00:00:00')-new Date(st.last+'T00:00:00'))/86400000)===1);
    var h='<div class="screen back">';
    h+='<div class="panel"><div class="row" style="justify-content:space-between;align-items:center"><h2 style="margin:0">📊 BOSS AVERAGE</h2>'+(streakOn?'<span class="pill hot">🔥 '+st.count+'-day streak</span>':'')+'</div>'+
      '<div class="avgwrap"><div class="avgfill" style="width:'+(avg||0)+'%"></div><div class="goal" style="left:'+GOAL+'%"><span>90</span></div><div class="avgnum">'+(avg===null?'No runs yet':avg+'%')+'</div></div>'+
      '<div class="row" style="justify-content:space-between"><span class="muted">Goal: <b style="color:#fff">90%</b> (white line)</span><span class="muted">'+runs.length+' run'+(runs.length===1?'':'s')+'</span></div>';
    if(runs.length) h+='<div class="history">'+runs.slice(-12).reverse().map(function(r){return '<span class="hist" style="background:'+histColor(r.pct)+'">'+(r.type==='final'?'FINAL':'MINI')+' '+Math.round(r.pct)+'%</span>'}).join('')+'</div>';
    h+='</div>';
    var fs=Store.getSaved('final'), ms=Store.getSaved('mini');
    h+='<a class="bossbtn" href="#/boss/final">⚔️ FINAL BOSS<small>130 questions · 30 from Ch 21 + 10 each from Ch 11–20'+(fs?' · SAVED RUN WAITING':'')+'</small></a>';
    h+='<a class="bossbtn mini" href="#/boss/mini">⚡ MINI BOSS<small>30 quick questions'+(ms?' · SAVED RUN WAITING':'')+'</small></a>';
    h+=App.weakHtml();
    h+='<h2 style="margin:22px 0 4px">📚 Chapters</h2><p class="muted" style="margin-top:0">Chapter 21 is 30 of the 130 final questions and was never tested in class. Start there.</p>';
    var act=Data.list.filter(function(m){return !Store.isArchived(m.id)}), arch=Data.list.filter(function(m){return Store.isArchived(m.id)});
    h+=act.map(function(m){return App.chCard(m,false)}).join('');
    if(arch.length) h+='<details class="archived panel"><summary>🗄 Archived ('+arch.length+')</summary>'+arch.map(function(m){return App.chCard(m,true)}).join('')+'</details>';
    h+='</div>';
    app().innerHTML=h;
    app().querySelectorAll('[data-arch]').forEach(function(b){b.onclick=function(){var id=+b.getAttribute('data-arch');Sound.tap();var a=Store.isArchived(id);Store.setArchived(id,!a);FX.toast(a?'Un-archived chapter '+id:'Archived chapter '+id+' (the Final Boss still includes it)');App.home();};});
  },
  lesson:function(id){
    var ch=Data.chapter(id), m=Data.meta(id);
    if(!ch){app().innerHTML='<div class="screen panel errbox">Chapter '+id+' isn\'t available. <a class="btn small" href="#/home">Home</a></div>';return;}
    app().innerHTML=Lesson.render(ch,m); Lesson.bind(app(),ch); window.scrollTo(0,0);
  },
  settings:function(){
    var h='<div class="screen"><h1>⚙️ Settings</h1>'+
      '<div class="panel"><h3>Sound</h3><button class="btn" id="muteSet">'+(Sound.isMuted()?'🔇 Sound is OFF (tap to turn on)':'🔊 Sound is ON (tap to mute)')+'</button></div>'+
      '<div class="panel"><h3>Move progress between devices</h3><p class="muted">No account needed. Make a code on one device, paste it on the other.</p>'+
      '<button class="btn cyan" id="getCode">🔑 Get sync code</button><div id="codeOut" class="hidden"><textarea id="codeText" readonly></textarea><button class="btn small" id="copyCode">📋 Copy</button></div>'+
      '<hr style="border:0;border-top:2px dashed #5b3aa0;margin:16px 0"><textarea id="pasteText" placeholder="Paste a sync code here"></textarea><button class="btn pink" id="loadCode" style="margin-top:8px">📥 Load sync code</button><p id="syncMsg" class="muted"></p></div>'+
      '<div class="panel"><h3>Danger zone</h3><button class="btn dark" id="resetAll">🗑 Reset all progress</button></div>'+
      '<a class="btn dark" href="#/home">← Back</a></div>';
    app().innerHTML=h;
    $('#muteSet').onclick=function(){App.toggleMute();App.settings();};
    $('#getCode').onclick=function(){$('#codeOut').classList.remove('hidden');$('#codeText').value=Store.syncCode();Sound.tap();};
    $('#copyCode').onclick=function(){var t=$('#codeText');t.focus();t.select();t.setSelectionRange(0,t.value.length);var ok=false;try{ok=document.execCommand('copy')}catch(e){}
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t.value).then(function(){FX.toast('Copied!')},function(){FX.toast(ok?'Copied!':'Select the text and copy it by hand')});}else FX.toast(ok?'Copied!':'Select the text and copy it by hand');};
    $('#loadCode').onclick=function(){
      var code=$('#pasteText').value, msg=$('#syncMsg');
      try{
        if(!code.trim()) throw new Error('empty');
        var bak=JSON.stringify(Store.get());
        var probe=JSON.parse(LZString.decompressFromEncodedURIComponent(code.replace(/\s+/g,''))||'null');
        if(!probe||probe.v!==1||!Array.isArray(probe.runs)) throw new Error('bad');
        if(!confirm('This will REPLACE the progress on this device with the code\'s progress. Continue?')) return;
        Store.loadSyncCode(code); Sound.setMuted(!!Store.get().settings.mute); App.syncMute();
        msg.textContent='✅ Progress loaded.'; FX.toast('Progress loaded!'); Sound.levelUp();
      }catch(e){msg.textContent='That code didn\'t work. Try copying it again.';Sound.buzz();}
    };
    $('#resetAll').onclick=function(){if(confirm('Delete ALL progress on this device? This can\'t be undone.')){Store.reset();FX.toast('Progress reset');App.settings();}};
  },
  toggleMute:function(){var m=!Sound.isMuted();Sound.setMuted(m);Store.setMute(m);App.syncMute();if(!m){Sound.unlock();Sound.tap();}},
  syncMute:function(){var b=$('#muteBtn');b.textContent=Sound.isMuted()?'🔇':'🔊';b.setAttribute('aria-pressed',Sound.isMuted());},
  route:function(){
    var parts=(location.hash.replace(/^#\/?/,'')||'home').split('/'), a=parts[0], b=parts[1];
    Quiz.leave(); if(window.Speech) Speech.stop(); Sound.swoosh();
    if(a==='lesson'&&b) return App.lesson(+b);
    if(a==='quiz'&&b) return Quiz.intro('chapter',+b);
    if(a==='boss'&&(b==='final'||b==='mini')) return Quiz.intro(b);
    if(a==='settings') return App.settings();
    App.home();
  },
  start:function(){
    Store.load(); Sound.setMuted(!!Store.get().settings.mute); App.syncMute();
    $('#muteBtn').onclick=App.toggleMute;
    ['pointerdown','touchend','keydown'].forEach(function(ev){document.addEventListener(ev,function(){Sound.unlock()},{once:true,passive:true})});
    app().innerHTML='<div class="screen panel"><h2>Loading the brain rot…</h2></div>';
    Data.load().then(function(){
      window.addEventListener('hashchange',App.route);
      if(Data.errors.length&&!Data.loadedIds().length){app().innerHTML='<div class="screen panel errbox"><h2>Couldn\'t load any chapters</h2><p>Check your connection and refresh.</p></div>';return;}
      App.route();
    }).catch(function(e){
      app().innerHTML='<div class="screen panel errbox"><h2>Couldn\'t load the app data</h2><p class="muted">'+esc(e.message)+'</p><button class="btn" onclick="location.reload()">Try again</button></div>';
    });
  }
};
window.App=App;
App.start();
})();
