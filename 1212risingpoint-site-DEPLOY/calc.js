/* RisingPoint free calculators. Planning aids only: not credit, legal or regulatory advice.
   Pure functions: each returns {rows:[[label,value]], pill:[cls,text]|null, list:[...]|null, title:string|null, note:string|null} or {err}. */
(function(root){
var NCO_INDUSTRY=0.57; // FDIC all-institution net charge-off rate, Q2 2026, percent (FRED QBPLNTLNNTCGOFFR)
var LANG=(typeof document!=='undefined'&&document.documentElement.lang||'en').slice(0,2),LOC={es:'es-ES',nl:'nl-NL',de:'de-DE'}[LANG]||'en-US',DICT=(root.RPCI18N||{})[LANG]||null;
function n(v,d){d=d===undefined?2:d;return Number(v).toLocaleString(LOC,{minimumFractionDigits:d,maximumFractionDigits:d})}
function money(v){var s=Math.round(Math.abs(v)).toLocaleString(LOC);return LOC==='en-US'?(v<0?'-$':'$')+s:(LOC==='nl-NL'?(v<0?'-':'')+'$ '+s:(v<0?'-':'')+s+' $')}
function TX(s){if(!DICT||typeof s!=='string')return s;if(DICT[s])return DICT[s];var ks=Object.keys(DICT).sort(function(a,b){return b.length-a.length}),tk=[];ks.forEach(function(k){if(s.indexOf(k)>-1){tk.push(DICT[k]);s=s.split(k).join('\u0001'+(tk.length-1)+'\u0002')}});return s.replace(/\u0001(\d+)\u0002/g,function(m,i){return tk[i]})}
function pct(v,d){return n(v*100,d===undefined?1:d)+'%'}
function xr(v){return n(v,2)+'x'}
function err(m){return {err:m}}
function pos(v){return typeof v==='number'&&isFinite(v)&&v>0}
function nn(v){return typeof v==='number'&&isFinite(v)&&v>=0}
var G='p',A='h',R='b';
var F={};

F['dscr-calculator']=function(v){
  if(!nn(v.noi)||!pos(v.ds)||!pos(v.cov))return err('Enter income of zero or more, and an annual debt service and covenant above zero.');
  var d=v.noi/v.ds,cush=d-v.cov,maxDs=v.noi/v.cov,fall=Math.max(0,1-v.cov*v.ds/v.noi);
  var p=d>=v.cov?[G,'Meets the covenant']:(d>=1?[A,'Below covenant, still covers debt']:[R,'Does not cover debt service']);
  var rows=[['DSCR',xr(d)],['Cushion over covenant',(cush>=0?'+':'')+xr(cush)],['Income can fall by',d>=v.cov?pct(fall):'0.0% (already below covenant)'],['Largest annual debt service at covenant',money(maxDs)]];
  if(d<v.cov)rows.push(['Extra income needed to meet covenant',money(v.cov*v.ds-v.noi)]);
  return {rows:rows,pill:p};
};

F['ltv-calculator']=function(v){
  if(!pos(v.loan)||!pos(v.value))return err('Enter a loan amount and a value above zero.');
  var ltv=v.loan/v.value,rows=[['Loan to value',pct(ltv)],['Borrower equity',money(v.value-v.loan)]],p;
  if(v.limit==='none'){rows.push(['Supervisory limit','No federal limit for this category']);return {rows:rows,pill:[A,'No federal limit applies'],note:'Your own credit policy may still set a limit.'};}
  var lim=Number(v.limit)/100,maxLoan=lim*v.value,fall=Math.max(0,1-v.loan/lim/v.value);
  rows.push(['Supervisory limit',pct(lim,0)],['Largest loan at the limit',money(maxLoan)],['Value can fall by',ltv<=lim?pct(fall):'0.0% (already above limit)'],['Margin to limit',(lim-ltv>=0?'+':'')+n((lim-ltv)*100,1)+' points']);
  p=ltv>lim?[R,'Above the supervisory limit']:(lim-ltv<=0.05?[A,'Within 5 points of the limit']:[G,'Within the limit']);
  return {rows:rows,pill:p};
};

F['debt-yield-calculator']=function(v){
  if(!nn(v.noi)||!pos(v.loan)||!pos(v.min))return err('Enter income of zero or more, a loan above zero and a minimum yield above zero.');
  var dy=v.noi/v.loan,min=v.min/100,maxLoan=v.noi/min,cush=Math.max(0,1-min*v.loan/v.noi);
  return {rows:[['Debt yield',pct(dy,2)],['Largest loan at your minimum',money(maxLoan)],['Income can fall by',dy>=min?pct(cush):'0.0% (already below minimum)']],pill:dy>=min?[G,'Meets the minimum']:[R,'Below the minimum']};
};

F['leverage-ratio-calculator']=function(v){
  if(!nn(v.total)||!nn(v.senior)||!nn(v.cash)||!pos(v.ebitda)||!pos(v.limit))return err('Enter debt and cash of zero or more, and EBITDA and a limit above zero.');
  if(v.senior>v.total)return err('Senior debt cannot be more than total debt.');
  var lev=v.total/v.ebitda,sen=v.senior/v.ebitda,net=(v.total-v.cash)/v.ebitda,cap=v.limit*v.ebitda,fall=Math.max(0,1-v.total/cap);
  return {rows:[['Total debt to EBITDA',xr(lev)],['Senior debt to EBITDA',xr(sen)],['Net debt to EBITDA',xr(net)],['Debt your limit allows',money(cap)],['EBITDA can fall by',lev<=v.limit?pct(fall):'0.0% (already above limit)']],pill:lev<=v.limit?(v.limit-lev<=0.25?[A,'Within 0.25x of the limit']:[G,'Within the limit']):[R,'Above the limit']};
};

F['global-cash-flow-calculator']=function(v){
  if(!nn(v.bcf)||!nn(v.oinc)||!nn(v.otax)||!nn(v.bds)||!nn(v.pds)||!pos(v.min))return err('Enter values of zero or more, and a minimum ratio above zero.');
  var ds=v.bds+v.pds;if(!(ds>0))return err('Enter at least one debt payment above zero.');
  var avail=v.bcf+v.oinc-v.otax,g=avail/ds;
  return {rows:[['Global DSCR',xr(g)],['Cash available for debt service',money(avail)],['Total annual debt service',money(ds)],['Cushion over minimum',(g-v.min>=0?'+':'')+xr(g-v.min)]],pill:g>=v.min?[G,'Meets the minimum']:(g>=1?[A,'Below minimum, still covers debt']:[R,'Does not cover debt service'])};
};

F['covenant-headroom-calculator']=function(v){
  if(!pos(v.actual)||!pos(v.threshold))return err('Enter an actual value and a covenant level above zero.');
  var h=v.type==='min'?1-v.threshold/v.actual:1-v.actual/v.threshold;
  var p=h<0?[R,'Covenant breached']:(h<0.10?[R,'Review now: under 10% headroom']:(h<0.25?[A,'Watch: 10% to 25% headroom']:[G,'Comfortable: 25% or more']));
  return {rows:[[v.type==='min'?'Actual versus minimum':'Actual versus maximum',xr(v.actual)+' vs '+xr(v.threshold)],['Earnings can fall by',h<0?'0.0% (breached)':pct(h)],['Headroom',h<0?'Breached by '+pct(-h):pct(h)]],pill:p,note:'Assumes the ratio moves in proportion to earnings. The review band is an illustration, not a policy.'};
};

F['expected-loss-calculator']=function(v){
  if(!nn(v.pd)||v.pd>100||!nn(v.lgd)||v.lgd>100||!nn(v.ead))return err('Enter probability and loss given default between 0 and 100, and an exposure of zero or more.');
  var r=(v.pd/100)*(v.lgd/100),el=r*v.ead;
  return {rows:[['Expected loss',money(el)],['Expected loss rate',pct(r,2)],['Minimum annual spread to cover expected loss',pct(r,2)],['Exposure after expected loss',money(v.ead-el)]],pill:null,note:'Spread shown covers expected loss only, for a one-year probability. It excludes funding cost, operating cost and capital.'};
};

F['net-charge-off-rate-calculator']=function(v){
  if(!nn(v.co)||!nn(v.rec)||!pos(v.avg)||!pos(v.months))return err('Enter charge-offs and recoveries of zero or more, average loans above zero and a period.');
  var net=v.co-v.rec,per=net/v.avg,ann=per*12/v.months,diff=(ann*100-NCO_INDUSTRY)*100;
  var p=ann*100<=NCO_INDUSTRY?[G,'At or below the FDIC industry rate']:(ann*100<=NCO_INDUSTRY*1.5?[A,'Up to 1.5 times the industry rate']:[R,'More than 1.5 times the industry rate']);
  return {rows:[['Net charge-offs',money(net)],['Rate for the period',pct(per,2)],['Annualised net charge-off rate',pct(ann,2)],['FDIC industry rate, Q2 2026',n(NCO_INDUSTRY,2)+'%'],['Difference from industry',(diff>=0?'+':'')+n(diff,0)+' basis points']],pill:p};
};

var TIERS=[
 ['Tier 1: Low','Basic logging and an owner for the agent.'],
 ['Tier 2: Moderate','Scope limits, a cost cap and a record of every action.'],
 ['Tier 3: High','Approval holds for consequential actions, reversibility checks and regular review of the record.'],
 ['Tier 4: Critical','Human approval on consequential actions, tight caps, a blast-radius limit, independent testing before launch and close monitoring.']];
F['ai-agent-risk-tier-calculator']=function(v){
  var ks=['q1','q2','q3','q4','q5','q6'],s=0;
  for(var i=0;i<ks.length;i++){var x=Number(v[ks[i]]);if(!(x===0||x===1||x===2))return err('Answer all six questions.');s+=x;}
  var t=s<=2?0:(s<=5?1:(s<=8?2:3));
  return {rows:[['Score',s+' of 12'],['Tier',TIERS[t][0]],['Controls to expect',TIERS[t][1]]],pill:[t<=1?G:(t===2?A:R),TIERS[t][0]],note:"RisingPoint's own illustrative method. It is not a regulatory standard."};
};

F['ai-agent-runaway-cost-calculator']=function(v){
  if(!pos(v.cost)||!pos(v.rate)||!pos(v.minutes)||!nn(v.cap))return err('Enter a cost, a rate and a time above zero, and a cap of zero or more.');
  var un=v.cost*v.rate*v.minutes,cp=v.cap>0?Math.min(un,v.cap*v.minutes/60):un;
  return {rows:[['Spend with no cap',money(un)],['Spend with the hourly cap',v.cap>0?money(cp):'No cap set'],['Spend avoided by the cap',money(un-cp)],['Actions that run before it is noticed',n(un/v.cost,0)+' without a cap'+(v.cap>0?', '+n(cp/v.cost,0)+' with it':'')]],pill:v.cap>0?(un-cp>0?[G,'Cap limits the loss']:[A,'Cap is above the spend']):[R,'No cap set']};
};

F['ai-agent-blast-radius-calculator']=function(v){
  if(!pos(v.rate)||!pos(v.minutes)||!nn(v.value)||!nn(v.cap))return err('Enter a rate and a time above zero, and a value and a cap of zero or more.');
  var un=v.rate*v.minutes,cp=v.cap>0?Math.min(un,v.cap*v.minutes/60):un;
  return {rows:[['Records damaged with no cap',n(un,0)],['Records damaged with the hourly cap',v.cap>0?n(cp,0):'No cap set'],['Value at risk with no cap',money(un*v.value)],['Value at risk with the cap',v.cap>0?money(cp*v.value):'No cap set'],['Records protected by the cap',n(un-cp,0)]],pill:v.cap>0?(un-cp>0?[G,'Cap limits the damage']:[A,'Cap is above the volume']):[R,'No cap set']};
};

F['ai-agent-approval-load-calculator']=function(v){
  if(!pos(v.actions)||!nn(v.held)||v.held>100||!pos(v.mins)||!pos(v.reviewers)||!pos(v.hours))return err('Enter actions, review time, reviewers and hours above zero, and a held share from 0 to 100.');
  var held=v.actions*v.held/100,hrs=held*v.mins/60,cap=v.reviewers*v.hours,u=hrs/cap,need=Math.ceil(hrs/v.hours-1e-9);
  return {rows:[['Actions held a day',n(held,0)],['Review hours needed a day',n(hrs,1)],['Review hours available a day',n(cap,1)],['Reviewer utilisation',pct(u,0)],['Reviewers needed',String(Math.max(need,0))],['Reviews left unfinished each day',n(Math.max(0,hrs-cap)*60/v.mins,0)]],pill:u<=0.7?[G,'Your team can keep up']:(u<=1?[A,'Close to capacity']:[R,'Backlog builds each day'])};
};

F['ai-agent-authority-checker']=function(v){
  if(!nn(v.amount)||!nn(v.per)||!nn(v.spent)||!nn(v.cap))return err('Enter amounts of zero or more.');
  var block=[],held=[];
  if(v.scope!=='in')block.push('Outside the agent’s scope');
  if(v.spent+v.amount>v.cap)block.push('Would pass the daily cap of '+money(v.cap));
  if(v.amount>v.per)held.push('Above the single-action limit of '+money(v.per)+': needs a named approver');
  if(v.rev!=='yes')held.push('Cannot be undone: needs a named approver');
  var verdict=block.length?'BLOCK':(held.length?'HELD':'PASS'),cls=verdict==='PASS'?G:(verdict==='HELD'?A:R);
  var reasons=block.concat(held);if(!reasons.length)reasons=['Within scope, limits and reversible'];
  return {rows:[['Verdict',verdict],['Daily headroom after this action',money(v.cap-(v.spent+v.amount))]],pill:[cls,verdict],list:reasons,title:'Reasons',note:'BLOCK stops the action. HELD parks it for a named human approver. PASS lets it run and records it. Illustration of how a rule behaves, not a customer case.'};
};

var EX=['We keep an inventory of every AI agent and where it runs.','Each agent has a named business owner.','Each agent has a written scope: what it may and may not touch.','Spending and request-rate limits are set for each agent.','A named person approves consequential actions.','Every action an agent takes is recorded.','We can reconstruct what an agent did and why, quickly.','Agents are tested before production and after changes.','We monitor agents and have an incident process.','We review the AI practices of our vendors.'];
F['ai-agent-examiner-readiness-checklist']=function(v){
  var s=0,gaps=[],y=0;
  for(var i=0;i<10;i++){var x=Number(v['e'+i]);if(!(x===0||x===0.5||x===1))return err('Answer all ten questions.');s+=x;if(x===1)y++;else gaps.push(EX[i]);}
  var sc=s/10,p=sc>=0.8?[G,'Strong start']:(sc>=0.5?[A,'Gaps to close']:[R,'Early stage']);
  return {rows:[['Readiness score',n(sc*100,0)+' out of 100'],['Questions fully met',y+' of 10']],pill:p,list:gaps.length?gaps.slice(0,3):['No gaps against these ten questions'],title:gaps.length?'Close these first':'Gaps',note:"RisingPoint's own illustrative checklist. It is not a regulatory standard."};
};

function html(r){
  if(DICT){r={err:r.err&&TX(r.err),pill:r.pill&&[r.pill[0],TX(r.pill[1])],rows:r.rows&&r.rows.map(function(x){return [TX(x[0]),TX(x[1])]}),list:r.list&&r.list.map(TX),title:r.title&&TX(r.title),note:r.note&&TX(r.note)}}
  if(r.err)return '<p class="cerr" role="alert">'+r.err+'</p>';
  var o='';
  if(r.pill)o+='<div class="cpill"><span class="pill '+r.pill[0]+'">'+r.pill[1]+'</span></div>';
  o+='<dl class="crows">'+r.rows.map(function(x){return '<div><dt>'+x[0]+'</dt><dd>'+x[1]+'</dd></div>'}).join('')+'</dl>';
  if(r.list)o+='<div class="clist"><b>'+(r.title||'Notes')+'</b><ul>'+r.list.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul></div>';
  if(r.note)o+='<p class="cnote">'+r.note+'</p>';
  return o;
}
root.RPCALC={fns:F,html:html,EX:EX,tiers:TIERS};
if(typeof module!=='undefined')module.exports=root.RPCALC;
})(typeof window!=='undefined'?window:globalThis);

/* browser wiring */
if(typeof document!=='undefined'){
(function(){
  var f=document.querySelector('[data-calc]');if(!f)return;
  var slug=f.getAttribute('data-calc'),out=document.getElementById('calc-out'),fired=false;
  function read(){var v={};f.querySelectorAll('[data-in]').forEach(function(el){var k=el.getAttribute('data-in');v[k]=el.tagName==='SELECT'?(isNaN(Number(el.value))||el.value===''?el.value:(el.getAttribute('data-str')?el.value:Number(el.value))):(el.value===''?NaN:Number(el.value))});return v}
  function run(){out.innerHTML=window.RPCALC.html(window.RPCALC.fns[slug](read()))}
  f.addEventListener('input',function(){if(!fired){fired=true;try{window.dispatchEvent(new CustomEvent('calculator_used',{detail:slug}))}catch(e){}}run()});
  f.addEventListener('submit',function(e){e.preventDefault();run()});
  run();
})();
}
