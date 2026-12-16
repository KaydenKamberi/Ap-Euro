/* Progress storage (localStorage) + sync codes. */
(function(){
var KEY='apeuro.progress.v1';
function fresh(){return {v:1,archived:{},termsSeen:{},sectionsRead:{},quizBest:{},chStats:{},runs:[],saved:{},streak:{count:0,best:0,last:''},bestCombo:0,settings:{mute:false}};}
var state=fresh(), memOnly=false;
function today(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
function dayDiff(a,b){return Math.round((new Date(b+'T00:00:00')-new Date(a+'T00:00:00'))/86400000);}
function merge(obj){var f=fresh();for(var k in f){if(obj[k]===undefined||obj[k]===null||typeof obj[k]!==typeof f[k]||Array.isArray(obj[k])!==Array.isArray(f[k])){obj[k]=f[k];}}return obj;}
function load(){
  try{var raw=localStorage.getItem(KEY); if(raw){var o=JSON.parse(raw); if(o&&typeof o==='object') state=merge(o);}}
  catch(e){memOnly=true; console.warn('localStorage unavailable; progress will not persist.');}
}
function save(){ if(memOnly) return; try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){memOnly=true;console.warn('Could not save progress.');} }
var Store={
  get:function(){return state},
  load:load, save:save, today:today,
  isArchived:function(id){return !!state.archived[id]},
  setArchived:function(id,v){if(v)state.archived[id]=true;else delete state.archived[id];save();},
  seeTerm:function(ch,t){var a=state.termsSeen[ch]||(state.termsSeen[ch]=[]);if(a.indexOf(t)<0){a.push(t);save();return true}return false},
  termsSeen:function(ch){return (state.termsSeen[ch]||[]).length},
  readSection:function(ch,i){var a=state.sectionsRead[ch]||(state.sectionsRead[ch]=[]);if(a.indexOf(i)<0){a.push(i);save();}},
  sectionsRead:function(ch){return (state.sectionsRead[ch]||[]).length},
  addStats:function(ch,c,t){var s=state.chStats[ch]||(state.chStats[ch]={c:0,t:0});s.c+=c;s.t+=t;},
  setBest:function(ch,pct){if(!(state.quizBest[ch]>=pct)){state.quizBest[ch]=pct;}save();},
  touchStreak:function(){
    var s=state.streak,t=today();
    if(s.last===t) return s;
    if(s.last && dayDiff(s.last,t)===1) s.count++; else s.count=1;
    s.last=t; if(s.count>s.best) s.best=s.count; save(); return s;
  },
  addRun:function(run){state.runs.push(run); if(state.runs.length>200) state.runs.shift(); save();},
  average:function(){var r=state.runs; if(!r.length) return null; var t=0; r.forEach(function(x){t+=x.pct}); return Math.round(t/r.length*10)/10;},
  /* weakest chapters by accuracy across all boss runs; seeded until real data exists */
  weakChapters:function(seed,valid){
    var tot={}; state.runs.forEach(function(r){for(var ch in (r.by||{})){var p=r.by[ch];var o=tot[ch]||(tot[ch]={c:0,t:0});o.c+=p[0];o.t+=p[1];}});
    var list=Object.keys(tot).filter(function(ch){return tot[ch].t>0&&valid.indexOf(+ch)>=0}).map(function(ch){return {ch:+ch,acc:tot[ch].c/tot[ch].t,seeded:false}});
    list.sort(function(a,b){return a.acc-b.acc});
    list=list.slice(0,3);
    if(list.length<3){seed.forEach(function(ch){if(list.length<3&&!list.some(function(x){return x.ch===ch})&&valid.indexOf(ch)>=0)list.push({ch:ch,acc:null,seeded:true})});}
    return list;
  },
  setSaved:function(key,val){if(val)state.saved[key]=val;else delete state.saved[key];save();},
  getSaved:function(key){return state.saved[key]||null},
  setMute:function(m){state.settings.mute=!!m;save();},
  syncCode:function(){return LZString.compressToEncodedURIComponent(JSON.stringify(state));},
  loadSyncCode:function(code){
    code=(code||'').replace(/\s+/g,'');
    if(!code) throw new Error('empty');
    var json=LZString.decompressFromEncodedURIComponent(code);
    if(!json) throw new Error('bad');
    var o=JSON.parse(json);
    if(!o||typeof o!=='object'||o.v!==1||typeof o.settings!=='object'||!Array.isArray(o.runs)) throw new Error('shape');
    state=merge(o); save();
  },
  reset:function(){var m=state.settings.mute;state=fresh();state.settings.mute=m;save();}
};
window.Store=Store;
})();
