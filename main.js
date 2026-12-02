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
    fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:body.toString()}).then(function(r){r.ok?done():fallback()}).catch(fallback);
  });}
})();
;(function(){document.querySelectorAll('.tx table').forEach(function(t){var h=[].map.call(t.querySelectorAll('thead th'),function(x){return x.textContent.trim()});
  t.querySelectorAll('tbody tr').forEach(function(r){[].forEach.call(r.children,function(c,i){if(i>0&&h[i])c.setAttribute('data-l',h[i])})})})})();
