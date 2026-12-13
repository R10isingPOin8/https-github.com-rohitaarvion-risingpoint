/* click-to-play simulations: nothing loads or plays until the visitor presses Run */
(function(){
var SC=[
 {t:'Secure login',h:'<div class="sm-sl"><img src="/assets/logo.png" alt="RisingPoint" height="34"><h4>Merchant Onboarding AI</h4><p>Login to your workspace</p><div class="sm-sb">Login with your work account</div><small>Single sign-on to your directory. Access revoked automatically on exit.</small></div>'},
 {t:'Intake and AI concierge',h:'<div class="sm-sc"><div class="sm-m sm-a">Hi, I am the onboarding assistant. Which product do you want to apply for?</div><div class="sm-m sm-u">Card acceptance for two retail outlets.</div><div class="sm-m sm-a">Thanks. Your checklist: company registration, owner ID, bank statement, outlet photos.</div></div>'},
 {t:'Document intelligence',h:'<div class="sm-sd"><div class="sm-df"><b>Registration certificate</b><span>Classified · 97% confidence</span></div><div class="sm-fl"><i>Legal name</i><u>Sample Trading Sdn Bhd</u></div><div class="sm-fl"><i>Registration no.</i><u>2019 0100 4412</u></div><div class="sm-fl"><i>Directors</i><u>2 found</u></div><div class="sm-fl sm-w"><i>Bank statement</i><u>Account holder mismatch flagged</u></div></div>'},
 {t:'eKYC and eKYB checks',h:'<ul class="sm-sk"><li>ID document verified</li><li>Face match</li><li>Business registration matched</li><li>Sanctions and watchlist screening</li><li>Credit bureau check (consent signed)</li><li>Nature of business vs high-risk industries list</li></ul>'},
 {t:'Human review',h:'<div class="sm-sr"><div class="sm-rk">Risk level <b class="sm-lo">LOW</b></div><p>Outcome of automated checks: 1 flag for the reviewer.</p><div class="sm-rb"><span>Onboarding team</span><button type="button" tabindex="-1">Approve</button><button type="button" tabindex="-1" class="sm-g">Request documents</button></div><small>Decision, reviewer and reason recorded in the audit trail.</small></div>'},
 {t:'Controlled activation',h:'<div class="sm-sa"><div class="sm-ok">&#10003;</div><h4>Merchant activated</h4><p>Downstream system confirmed. Merchant ID linked to the case.</p><small>Notifications sent · Audit record sealed</small></div>'}];
var D=5000;
function mk(root){
 var play=root.querySelector('[data-run]'),stage=root.querySelector('.sm-ss'),steps=root.querySelector('.sm-st2'),bar=root.querySelector('.sm-pb2 u'),tm=null,i=0,t0=0,raf=0,on=false;
 var hi=root.querySelector('.sm-sbar img'),LOGO=hi?hi.getAttribute('src').replace('logo-white','logo'):'/assets/logo.png';
 steps.innerHTML=SC.map(function(s,k){return '<li><b>'+(k+1)+'</b>'+s.t+'</li>'}).join('');
 function show(k){i=k;stage.innerHTML='<div class="sm-sw">'+SC[k].h.replace('/assets/logo.png',LOGO)+'</div>';[].forEach.call(steps.children,function(li,j){li.className=j<k?'sm-d':(j===k?'sm-on':'')});
  var ck=stage.querySelectorAll('.sm-sk li');ck.forEach(function(li,j){setTimeout(function(){if(on&&i===k)li.className='sm-ok'},500+j*600)});}
 function tick(){if(!on)return;var el=performance.now()-t0,tot=D*SC.length;if(el>=tot){t0=performance.now();el=0}
  bar.style.width=(el/tot*100)+'%';var k=Math.floor(el/D);if(k!==i)show(k);raf=requestAnimationFrame(tick)}
 function start(){on=true;root.classList.add('playing');play.textContent='Pause';t0=performance.now();show(0);cancelAnimationFrame(raf);tick()}
 function stop(){on=false;root.classList.remove('playing');play.textContent='Run simulation';cancelAnimationFrame(raf)}
 play.addEventListener('click',function(){on?stop():start()});
 show(0);
}
document.querySelectorAll('[data-sim="onboard"]').forEach(mk);
/* click-to-load video */
document.querySelectorAll('[data-vid]').forEach(function(b){b.addEventListener('click',function(){
 var w=b.parentNode,v=document.createElement('video');v.src=b.dataset.vid;v.setAttribute('playsinline','');v.muted=true;v.loop=true;v.controls=true;v.autoplay=true;v.poster=b.dataset.poster||'';v.setAttribute('aria-label',b.dataset.label||'Video');
 w.replaceChild(v,b);v.play&&v.play().catch(function(){})})});
/* click-to-load Vimeo */
document.querySelectorAll('[data-vimeo]').forEach(function(b){b.addEventListener('click',function(){
 var f=document.createElement('iframe');f.src='https://player.vimeo.com/video/'+b.dataset.vimeo+'?autoplay=1&title=0&byline=0&portrait=0';f.allow='autoplay; fullscreen; picture-in-picture';f.setAttribute('allowfullscreen','');f.title=b.dataset.label||'Video';f.loading='lazy';
 b.parentNode.replaceChild(f,b)})});
})();
