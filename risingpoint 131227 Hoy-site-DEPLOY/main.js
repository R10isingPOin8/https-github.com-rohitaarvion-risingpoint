(function(){
  var rv=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(e){io.observe(e)});
  }else{rv.forEach(function(e){e.classList.add('in')})}
  var v=document.getElementById('herovid');
  if(v){
    var mob=window.matchMedia('(max-width: 760px)').matches;
    v.poster=v.getAttribute(mob?'data-poster-m':'data-poster');
    if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){
      v.addEventListener('error',function(){v.removeAttribute('src');v.load()});
      v.src=v.getAttribute(mob?'data-src-m':'data-src');
      var p=v.play();if(p&&p.catch)p.catch(function(){});
    }
  }
})();
(function(){
  var b=document.querySelector('.menu-btn'),n=document.querySelector('.mnav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});}
  // cookie consent (no analytics loaded until "Accept all")
  try{
    var k='rp-consent',c=localStorage.getItem(k),bar=document.getElementById('consent');
    if(bar&&!c){bar.hidden=false}
    document.querySelectorAll('[data-consent]').forEach(function(x){x.addEventListener('click',function(){try{localStorage.setItem(k,x.getAttribute('data-consent'))}catch(e){}bar.hidden=true;})});
    document.querySelectorAll('[data-open-consent]').forEach(function(x){x.addEventListener('click',function(e){e.preventDefault();bar.hidden=false})});
  }catch(e){var bar2=document.getElementById('consent');if(bar2)bar2.hidden=false}
  // contact form: sent straight to the team through the host's form handling; falls back to the visitor's email app
  var f=document.getElementById('enq');
  if(f){f.addEventListener('submit',function(e){e.preventDefault();
    var to=f.getAttribute('data-to'),d=new FormData(f),l=[],btn=f.querySelector('button[type=submit]');
    d.forEach(function(v,k){if(k!=='consent'&&k!=='form-name'&&k!=='bot-field'&&v)l.push(k+': '+v)});
    var s='Enquiry from '+(d.get('Name')||'website')+' \u2014 '+(d.get('Company')||'');
    function fallback(){window.location.href='mailto:'+to+'?subject='+encodeURIComponent(s)+'&body='+encodeURIComponent(l.join('\n'));var ok=document.getElementById('enq-ok');if(ok)ok.hidden=false;if(btn)btn.disabled=false}
    function done(){var m=document.getElementById('enq-sent');if(m)m.hidden=false;f.reset();if(btn)btn.disabled=false}
    if(btn)btn.disabled=true;
    var body=new URLSearchParams();d.forEach(function(v,k){body.append(k,v)});
    if(!window.fetch||location.protocol==='file:'){fallback();return}
    // Send straight to the team through Netlify Forms; only if that fails, open the visitor's email app as a backup.
    try{fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:body.toString()}).then(function(r){if(r&&r.ok){done()}else{fallback()}}).catch(function(){fallback()})}catch(x){fallback()}
    return;
  });}
})();
;(function(){document.querySelectorAll('.tx table').forEach(function(t){var h=[].map.call(t.querySelectorAll('thead th'),function(x){return x.textContent.trim()});
  t.querySelectorAll('tbody tr').forEach(function(r){[].forEach.call(r.children,function(c,i){if(i>0&&h[i])c.setAttribute('data-l',h[i])})})})})();
/* ROI estimators (illustrative; no data stored) */
(function(){
var F={
 bank:function(v){var red=(v.cur-v.ai)/v.cur*100,h=v.apps*12*(v.cur-v.ai)/60,g=h*v.rate,n=g-v.cost;return{red:red,hours:h,gross:g,net:n,roi:n/v.cost*100}},
 ins:function(v){var pm=v.leads*(v.proj-v.cur)/100,py=pm*12,p=py*v.prem;return{pm:pm,py:py,'prem$':p,'cm$':p*v.cm/100}},
 hc:function(v){var a=v.calls*v.un/100*v.bk/100,m=a*v.val;return{apm:a,mv:m,av:m*12}}};
function fmt(x,u){if(!isFinite(x))return'-';var t=u==='%'?(Math.round(x*10)/10).toLocaleString('en-US'):Math.round(x).toLocaleString('en-US');return u==='$'?'$'+t:(u==='%'?t+'%':t)}
document.querySelectorAll('[data-roi]').forEach(function(root){
  var k=root.dataset.roi,ins=root.querySelectorAll('[data-roi-in]'),outs=root.querySelectorAll('[data-roi-out]');
  function run(){var v={};ins.forEach(function(i){v[i.dataset.roiIn]=parseFloat(i.value)||0});var r=F[k](v);outs.forEach(function(o){o.textContent=fmt(r[o.dataset.roiOut],o.dataset.u)})}
  ins.forEach(function(i){i.addEventListener('input',run)});run();
});
})();
(function(){try{var q=new URLSearchParams(location.search);if(q.get('topic')==='demo'){var f=document.getElementById('enq');if(f){var t=f.querySelector('textarea');if(t&&!t.value)t.value='I would like to book a demo. ';var h=document.querySelector('h1');}}}catch(e){}})();
