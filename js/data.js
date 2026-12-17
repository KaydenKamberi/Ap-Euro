/* Loads data/chapters.json + data/chNN.json, validates them, and picks questions. */
(function(){
var VERSION='1';
var Data={config:{},list:[],byId:{},errors:[]};
function str(x){return typeof x==='string'&&x.trim().length>0}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
Data.shuffle=shuffle;
function getJSON(url){return fetch(url+'?v='+VERSION,{cache:'no-cache'}).then(function(r){if(!r.ok)throw new Error(url+' returned '+r.status);return r.json();});}

function validate(raw,meta){
  var warns=[];
  if(!raw||typeof raw!=='object') throw new Error('not an object');
  var ch={id:meta.id,meta:meta,title:str(raw.title)?raw.title:meta.title,intro:str(raw.intro)?raw.intro:'',sections:[],terms:[],finalTopics:[],questions:[]};
  (Array.isArray(raw.sections)?raw.sections:[]).forEach(function(s,i){
    if(s&&str(s.heading)&&str(s.text)) ch.sections.push({heading:s.heading,text:s.text,icon:s.icon||'star',images:Array.isArray(s.images)?s.images.filter(function(im){return im&&str(im.src)}):[],extra:!!s.extra});
    else warns.push('section '+i+' skipped');
  });
  var seenT={};
  (Array.isArray(raw.terms)?raw.terms:[]).forEach(function(t,i){
    if(t&&str(t.id)&&str(t.name)&&str(t.what)&&!seenT[t.id]){seenT[t.id]=1;ch.terms.push({id:t.id,name:t.name,icon:t.icon||'',what:t.what,who:t.who||'',why:t.why||'',outcome:t.outcome||'',whyItMatters:t.whyItMatters||'',onFinal:!!t.onFinal});}
    else warns.push('term '+i+' skipped');
  });
  (Array.isArray(raw.finalTopics)?raw.finalTopics:[]).forEach(function(t){if(t&&str(t.id)&&str(t.name))ch.finalTopics.push({id:t.id,name:t.name,term:t.term||''});});
  var seenQ={};
  (Array.isArray(raw.questions)?raw.questions:[]).forEach(function(q,i){
    if(!q||typeof q!=='object'){warns.push('question '+i+' skipped');return;}
    var id=str(q.id)&&!seenQ[q.id]?q.id:('q'+i); seenQ[id]=1;
    var base={id:id,ch:meta.id,topic:q.topic||'',prompt:q.prompt,explanation:str(q.explanation)?q.explanation:''};
    if(!str(q.prompt)){warns.push('question '+id+' has no prompt');return;}
    if(q.type==='mc'){
      if(Array.isArray(q.options)&&q.options.length>=2&&q.options.every(str)&&Number.isInteger(q.answer)&&q.answer>=0&&q.answer<q.options.length){
        base.type='mc';base.options=q.options;base.answer=q.answer;ch.questions.push(base);
      } else warns.push('question '+id+' invalid mc');
    } else if(q.type==='match'){
      if(Array.isArray(q.pairs)&&q.pairs.length>=2&&q.pairs.every(function(p){return Array.isArray(p)&&str(p[0])&&str(p[1])})){
        base.type='match';base.pairs=q.pairs;ch.questions.push(base);
      } else warns.push('question '+id+' invalid match');
    } else warns.push('question '+id+' unknown type');
  });
  if(!ch.sections.length&&!ch.questions.length) throw new Error('no usable lesson or questions');
  if(warns.length) console.warn('Chapter '+meta.id+' warnings: '+warns.join('; '));
  return ch;
}

Data.load=function(){
  return getJSON('data/chapters.json').then(function(cfg){
    Data.config=cfg.config||{};
    var metas=(Array.isArray(cfg.chapters)?cfg.chapters:[]).filter(function(m){return m&&Number.isInteger(m.id)&&str(m.file)});
    return Promise.all(metas.map(function(m){
      return getJSON(m.file).then(function(raw){
        var ch=validate(raw,m); Data.byId[m.id]=ch; return ch;
      }).catch(function(e){
        Data.errors.push({id:m.id,title:m.title,msg:e.message}); console.warn('Chapter '+m.id+' failed to load: '+e.message);
        return null;
      });
    })).then(function(){
      Data.list=metas;
    });
  });
};
Data.chapter=function(id){return Data.byId[id]||null};
Data.meta=function(id){for(var i=0;i<Data.list.length;i++)if(Data.list[i].id===id)return Data.list[i];return null};
Data.loadedIds=function(){return Data.list.map(function(m){return m.id}).filter(function(id){return Data.byId[id]})};
Data.getQ=function(chId,qid){var c=Data.byId[chId];if(!c)return null;for(var i=0;i<c.questions.length;i++)if(c.questions[i].id===qid)return c.questions[i];return null};

/* pick n questions from one chapter; at least half from teacher-listed (or main) topics */
Data.pick=function(chId,n){
  var c=Data.byId[chId]; if(!c) return [];
  var fin=shuffle(c.questions.filter(function(q){return q.topic})), oth=shuffle(c.questions.filter(function(q){return !q.topic}));
  var need=Math.min(Math.ceil(n/2),fin.length), out=fin.slice(0,need);
  var rest=shuffle(fin.slice(need).concat(oth));
  out=out.concat(rest.slice(0,Math.max(0,n-out.length)));
  return shuffle(out);
};
Data.countCfg=function(kind,chId){var c=(Data.config[kind]||{}).counts||{};return c[chId]!==undefined?c[chId]:(c['default']!==undefined?c['default']:0)};
Data.bossChapters=function(kind){
  var ids=kind==='final'?((Data.config.finalBoss||{}).chapters||Data.list.map(function(m){return m.id})):Data.loadedIds().filter(function(id){return !window.Store.isArchived(id)});
  if(kind==='mini'){var fb=(Data.config.finalBoss||{}).chapters; if(fb) ids=ids.filter(function(id){return fb.indexOf(id)>=0});}
  return ids;
};
/* builds a boss run: returns {items:[{ch,q}], missing:n} */
Data.buildBoss=function(kind){
  var cfgKey=kind==='final'?'finalBoss':'miniBoss', items=[], missing=0;
  Data.bossChapters(kind).forEach(function(id){
    var want=Data.countCfg(cfgKey,id), got=Data.pick(id,want);
    missing+=want-got.length; got.forEach(function(q){items.push({ch:id,q:q})});
  });
  return {items:shuffle(items),missing:missing};
};
/* chapter quiz: QUIZ_MAX questions at most. Up to 5 review questions from earlier, unarchived
   chapters (2 from the closest, then 1 each), and the rest from chapter N. */
var QUIZ_MAX=25, REVIEW=[2,1,1,1];
Data.buildQuiz=function(chId){
  var c=Data.byId[chId]; if(!c) return {items:[]};
  var items=[], order=Data.list.map(function(m){return m.id});
  order.slice(0,Math.max(0,order.indexOf(chId))).reverse().filter(function(id){
    return Data.byId[id]&&!window.Store.isArchived(id);
  }).slice(0,REVIEW.length).forEach(function(id,i){
    Data.pick(id,REVIEW[i]).forEach(function(q){items.push({ch:id,q:q})});
  });
  Data.pick(chId,QUIZ_MAX-items.length).forEach(function(q){items.push({ch:chId,q:q})});
  return {items:shuffle(items)};
};
window.Data=Data;
})();
