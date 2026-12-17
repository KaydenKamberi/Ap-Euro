/* Lesson pages: sections, highlighted terms with expandable cards, images, progress tracking. */
(function(){
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function inline(text,termMap){
  var s=esc(text);
  s=s.replace(/\[\[([a-z0-9_\-]+)\|([^\]]+)\]\]/gi,function(m,id,shown){
    if(!termMap[id]) return shown;
    return '<span class="term" role="button" tabindex="0" data-term="'+id+'">'+shown+'</span>';
  });
  return s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
}
function body(text,termMap){
  return text.split(/\n\s*\n/).map(function(block){
    var lines=block.split('\n');
    if(lines.every(function(l){return /^\s*- /.test(l)})) return '<ul>'+lines.map(function(l){return '<li>'+inline(l.replace(/^\s*- /,''),termMap)+'</li>'}).join('')+'</ul>';
    return '<p>'+inline(block.replace(/\n/g,' '),termMap)+'</p>';
  });
}
function figure(im){return '<figure><img src="'+esc(im.src)+'" alt="'+esc(im.caption||'Illustration from the textbook')+'" loading="lazy" onerror="this.parentNode.style.display=\'none\'">'+(im.caption?'<figcaption>'+esc(im.caption)+'</figcaption>':'')+'</figure>';}
function section(s,i,termMap){
  var parts=body(s.text,termMap), figs=(s.images||[]).map(figure).join('');
  var html=parts.length?parts[0]+figs+parts.slice(1).join(''):figs;
  return '<section class="readtext" data-sec="'+i+'"><h2>'+Pixel.svg(s.icon,34)+'<span>'+esc(s.heading)+'</span></h2>'+html+'</section>';
}
function card(t,ch){
  var fin=t.onFinal?'<span class="badge-final">🎯 ON THE FINAL</span><br>':'';
  function row(l,v){return v?'<dt>'+l+'</dt><dd>'+inline(v,{})+'</dd>':''}
  return '<div><div class="tcinner">'+fin+'<h3>'+(t.icon?Pixel.svg(t.icon,30):'')+'<span>'+esc(t.name)+'</span></h3><dl style="margin:0">'+
    row('What it is',t.what)+row('Who',t.who)+row('Why it happened',t.why)+row('How it ended / what came of it',t.outcome)+row('Why it matters for the test',t.whyItMatters)+'</dl></div></div>';
}
var Lesson={
  render:function(ch,meta){
    var termMap={}; ch.terms.forEach(function(t){termMap[t.id]=t});
    var main=ch.sections.filter(function(s){return !s.extra}), extra=ch.sections.filter(function(s){return s.extra});
    var h='<div class="screen"><div class="lesson-head"><div class="chicon">'+Pixel.svg(meta.icon||'book',44)+'</div><div><div class="chnum">CHAPTER '+ch.id+(meta.priorityLabel?' · '+esc(meta.priorityLabel):'')+'</div><h1>'+esc(ch.title)+'</h1></div></div>';
    h+='<div class="row" style="margin:10px 0;align-items:center"><span class="pill y" id="termCounter"></span><span class="muted">Tap the <span class="term" style="color:#000">yellow words</span> to open a card.</span></div>';
    h+='<div id="reader" class="reader idle"><button class="btn pink rd-start" type="button">🔊 Read to me</button>'+
      '<label class="rd-cardsl"><input type="checkbox" class="rd-cards"> Read term cards aloud</label>'+
      '<div class="rd-ctl"><button class="rbtn rd-prev" type="button" aria-label="Previous sentence">⏮</button><button class="rbtn rd-pp" type="button" aria-label="Pause">⏸</button><button class="rbtn rd-next" type="button" aria-label="Next sentence">⏭</button>'+
      '<select class="rd-rate" aria-label="Reading speed"><option value="0.75">0.75x</option><option value="1">1x</option><option value="1.25">1.25x</option><option value="1.5">1.5x</option><option value="1.75">1.75x</option><option value="2">2x</option></select>'+
      '<button class="rbtn rd-x" type="button" aria-label="Stop reading">✖</button><span class="rd-stat muted"></span></div></div>';
    if(ch.intro) h+='<div class="readtext"><p>'+inline(ch.intro,termMap)+'</p></div>';
    if(ch.finalTopics.length){
      h+='<div class="finalbox"><h3>🎯 '+(meta.teacherList?'TEACHER SAID THESE ARE ON THE FINAL':'MAIN TOPICS: EXPECT THESE ON THE FINAL')+'</h3><ul>'+
        ch.finalTopics.map(function(t){return '<li>'+(t.term&&termMap[t.term]?'<a href="javascript:void(0)" class="toplink" data-term="'+esc(t.term)+'">'+esc(t.name)+'</a>':esc(t.name))+'</li>'}).join('')+'</ul></div>';
    }
    main.forEach(function(s){h+=section(s,ch.sections.indexOf(s),termMap)});
    if(extra.length){h+='<details class="extra"><summary>📎 Extra details (skip if short on time)</summary>'+extra.map(function(s){return section(s,ch.sections.indexOf(s),termMap)}).join('')+'</details>';}
    h+='<div class="lesson-foot"><a class="btn pink" style="flex:1" href="#/quiz/'+ch.id+'">📝 Take the quiz</a><a class="btn dark" href="#/home">🏠 Home</a></div></div>';
    return h;
  },
  bind:function(root,ch){
    var termMap={}; ch.terms.forEach(function(t){termMap[t.id]=t});
    var openC=null;
    if(window.Speech) Speech.attach(root);
    function counter(){var el=root.querySelector('#termCounter'); if(el) el.textContent='🔎 Terms discovered: '+Store.termsSeen(ch.id)+' / '+ch.terms.length;}
    function closeOpen(){if(!openC)return;if(window.Speech)Speech.cancelCard();var c=openC.card;c.classList.remove('open');openC.span.classList.remove('open');setTimeout(function(){c.remove()},330);openC=null;}
    function openTerm(span){
      if(openC&&openC.span===span){closeOpen();return;}
      closeOpen();
      var t=termMap[span.getAttribute('data-term')]; if(!t) return;
      var c=document.createElement('div'); c.className='termcard'; c.innerHTML=card(t,ch);
      var block=span.closest('p,li'); if(block&&block.tagName==='LI') block=block.parentNode; if(!block) block=span.parentNode;
      block.insertAdjacentElement('afterend',c);
      requestAnimationFrame(function(){requestAnimationFrame(function(){c.classList.add('open')})});
      span.classList.add('open','seen'); openC={span:span,card:c};
      Sound.tap(); if(Store.seeTerm(ch.id,t.id)) counter(); if(window.Speech) Speech.card(Speech.cardText(t));
    }
    root.addEventListener('click',function(e){
      var tl=e.target.closest('.toplink');
      if(tl){var s=root.querySelector('.term[data-term="'+tl.getAttribute('data-term')+'"]'); if(s){var det=s.closest('details'); if(det) det.open=true; s.scrollIntoView({behavior:FX.reduced?'auto':'smooth',block:'center'}); setTimeout(function(){openTerm(s)},350);} return;}
      var sp=e.target.closest('.term'); if(sp&&root.contains(sp)&&sp.hasAttribute('data-term')){openTerm(sp);return;}
      if(!e.target.closest('.termcard,.reader')) closeOpen();
    });
    root.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('term')){e.preventDefault();openTerm(e.target);}});
    root.querySelectorAll('.term[data-term]').forEach(function(s){if((Store.get().termsSeen[ch.id]||[]).indexOf(s.getAttribute('data-term'))>=0)s.classList.add('seen')});
    counter();
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){Store.readSection(ch.id,+en.target.getAttribute('data-sec'));io.unobserve(en.target);}})},{threshold:.35});
      root.querySelectorAll('.readtext[data-sec]').forEach(function(s){io.observe(s)});
    } else root.querySelectorAll('.readtext[data-sec]').forEach(function(s){Store.readSection(ch.id,+s.getAttribute('data-sec'))});
  },
  progress:function(ch){
    var main=ch.sections.map(function(s,i){return s.extra?-1:i}).filter(function(i){return i>=0});
    if(!main.length) return 0;
    var read=(Store.get().sectionsRead[ch.id]||[]).filter(function(i){return main.indexOf(i)>=0}).length;
    return Math.round(read/main.length*100);
  }
};
window.Lesson=Lesson;
})();
