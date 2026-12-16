/* Pixel art icons: chunky grids rendered as inline SVG. Rows are padded to a square so typos can't break them. */
(function(){
var PAL={K:'#000',W:'#fff',Y:'#ffe600',O:'#ff9100',R:'#ff2e4d',P:'#ff8ad8',B:'#2b6cff',C:'#00e5ff',G:'#39d41a',N:'#9c5a2b',S:'#b9b9c9',D:'#5a5a6e',M:'#9b4dff',L:'#d9ffb0'};
var ICONS={
crown:["..........","Y...YY...Y","YY..YY..YY","YYY.YY.YYY","YYYYYYYYYY","YKYYRRYYKY","YYYYYYYYYY","KKKKKKKKKK"],
swords:["S......S..","SS....SS..",".SS..SS...","..SSSS....","...SS.....","..NSSN....",".NN..NN...","N......N.."],
scroll:[".NNNNNNNN.","NWWWWWWWWN","NWKKKKKKWN","NWWWWWWWWN","NWKKKKWWWN","NWWWWWWWWN","NWKKKKKKWN",".NNNNNNNN."],
guillotine:["NNNNNNNN..","N.SS...N..","N.SS...N..","N.SS.W.N..","N.SSWKWN..","N.SS.W.N..","NNNNNNNNN.","DDDDDDDDDD"],
skull:["..WWWWWW..",".WWWWWWWW.","WWWWWWWWWW","WKKWWWWKKW","WKWWWWWWKW","WWWWKKWWWW",".WWWWWWWW.","..WKWKWK.."],
ship:["....N.....","...NWW....","..NWWWW...","..NWWWWW..","..N.......","NNNNNNNNN.",".NNNNNNN..","BBBBBBBBBB"],
book:[".RRRRRRRR.","RWWWWWWWWR","RWKKKKKKWR","RWWWWWWWWR","RWKKKKWWWR","RWWWWWWWWR","RRRRRRRRRR",".KKKKKKKK."],
cross:["....YY....","....YY....","...YYYY...","YYYYYYYYYY","YYYYYYYYYY","...YYYY...","....YY....","....YY...."],
cannon:["..........","......DD..",".....DDDD.","SSSSSDDD..","SSSSSSDD..","DDDDDDD...",".NN..NN...","NNNNNNNN.."],
factory:["..D.D.....","..D.D.....","..D.D.....","RRRRRRRRRR","RWRWRWRWRR","RRRRRRRRRR","RWRWRWRWRR","RRRRRRRRRR"],
flag:["N.........","NRRRRRRR..","NRRRRRRRRR","NWWWWWWWWW","NWWWWWWWW.","NBBBBBBB..","N.........","N........."],
quill:["......WWW.",".....WWWW.","....WWWW..","...WWWW...","..WWWW....",".WWWW.....","KWW.......","K........."],
globe:["..BBBBBB..",".BBGGBBBB.","BBGGGBBBBB","BBGGBBGGBB","BBBBBBGGGB","BBBBBGGGBB",".BBBBGGBB.","..BBBBBB.."],
castle:["S.S.S.S.S.","SSSSSSSSSS","SSSSSSSSSS","SSS.KK.SSS","SSS.KK.SSS","SSS.KK.SSS","SSSKKKKSSS","SSSSSSSSSS"],
coin:["..YYYYYY..",".YYOOOOYY.","YYOYYYYOYY","YOYYOOYYOY","YOYYOOYYOY","YYOYYYYOYY",".YYOOOOYY.","..YYYYYY.."],
bulb:["..YYYYYY..",".YYYWYYYY.","YYYWYYYYYY","YYYYYYYYYY",".YYYYYYYY.","..YYYYYY..","...DDDD...","...DDDD..."],
star:["....YY....","....YY....","YYYYYYYYYY",".YYYYYYYY.","..YYYYYY..","..YYYYYY..",".YYY..YYY.","YY......YY"],
fire:["....O.....","...OO.O...","..OOOOO...","..OOYOOO..",".OOYYYOOO.",".OOYYYOOO.","..OOYYOO..","...OOOO..."],
brain:["..PPPPPP..",".PPKPPKPP.","PPPKPPKPPP","PKPPPKPPKP","PPPKPPKPPP","PPKPPPPKPP",".PPPKKPPP.","..PPPPPP.."],
trophy:["YYYYYYYYYY","Y.YYYYYY.Y","YYYYYYYYYY",".YYYYYYYY.","..YYYYYY..","....YY....","...YYYY...","..NNNNNN.."],
heart:[".RR....RR.","RRRR..RRRR","RRRRRRRRRR","RRRRRRRRRR",".RRRRRRRR.","..RRRRRR..","...RRRR...","....RR...."],
plague:["..GGGGGG..",".GGGGGGGG.","GGWKGGWKGG","GGGGGGGGGG","GGGKKKKGGG","GGKGGGGKGG",".GGGGGGGG.","..GGGGGG.."],
money:["GGGGGGGGGG","GLLLLLLLLG","GLLLYYLLLG","GLLYLLYLLG","GLLLYYLLLG","GLLLLLLLLG","GGGGGGGGGG",".........."],
cannonball:["..........","...DDDD...","..DDWDDD..",".DDWDDDDD.",".DDDDDDDD.",".DDDDDDDD.","..DDDDDD..","...DDDD..."],
hat:["....KK....","...KKKK...","...KKKK...","..KKKKKK..","KKKKKKKKKK","..RRRRRR..",".........."],
eyes:["..........","WWWW.WWWW.","WKKW.WKKW.","WKKW.WKKW.","WWWW.WWWW.","..........","..........",".........."]
};
function svg(id,size){
  var g=ICONS[id]||ICONS.star, h=g.length, w=0, i, j;
  for(i=0;i<h;i++) w=Math.max(w,g[i].length);
  var n=Math.max(w,h), out='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+n+' '+n+'" width="'+(size||48)+'" height="'+(size||48)+'" shape-rendering="crispEdges" aria-hidden="true">';
  var oy=Math.floor((n-h)/2);
  for(i=0;i<h;i++){var row=g[i];for(j=0;j<row.length;j++){var c=row[j];if(c!=='.'&&PAL[c])out+='<rect x="'+j+'" y="'+(i+oy)+'" width="1.02" height="1.02" fill="'+PAL[c]+'"/>';}}
  return out+'</svg>';
}
window.Pixel={svg:svg,has:function(id){return !!ICONS[id]},ids:Object.keys(ICONS)};
})();
