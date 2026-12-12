/* Runtime translator for dashboards (generated data lives in rt-i18n.js). English pages never load this. */
(function(){
var L=(document.documentElement.lang||'en').slice(0,2),R=window.RPRT&&window.RPRT[L];if(!R)return;
var P=R.p.map(function(x){return [new RegExp(x[0]),x[1]]});
function dec(s){return /^\d+\.\d{1,2}$/.test(s)?s.replace('.',','):s}
function tr(t,depth){
  if(depth>3)return t;
  if(Object.prototype.hasOwnProperty.call(R.d,t))return R.d[t];
  for(var i=0;i<P.length;i++){var m=P[i][0].exec(t);if(m){
    var parts=m.slice(1).map(function(g){return Object.prototype.hasOwnProperty.call(R.d,g)?R.d[g]:(/^(.+) ·|^→|^Cases at/.test(g)?tr(g,depth+1):dec(g))});
    return P[i][1].replace(/\\(\d)/g,function(_,n){return parts[+n-1]})}}
  return t;
}
function node(n){var v=n.nodeValue,t=v.trim();if(!t)return;var o=tr(t,0);if(o!==t)n.nodeValue=v.replace(t,function(){return o})}
function walk(root){
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n,list=[];while(n=w.nextNode()){if(!(n.parentNode&&/^(PRE|SCRIPT|STYLE)$/.test(n.parentNode.nodeName)&&n.parentNode.className.indexOf('sm3')<0))list.push(n)}
  list.forEach(node);
  (root.querySelectorAll?root.querySelectorAll('[aria-label]'):[]).forEach(function(a){var v=a.getAttribute('aria-label'),o=tr(v,0);if(o!==v)a.setAttribute('aria-label',o)});
}
var roots=[].slice.call(document.querySelectorAll('[data-dash]')),busy=false;
var mo=new MutationObserver(function(){if(busy)return;busy=true;mo.disconnect();roots.forEach(walk);roots.forEach(obs);busy=false});
function obs(r){mo.observe(r,{childList:true,subtree:true})}
roots.forEach(obs);
document.addEventListener('DOMContentLoaded',function(){roots.forEach(walk)});
window.RPTR=tr;
})();
