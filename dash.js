/* Illustrative product consoles. All data below is synthetic; nothing here is live telemetry.
   Every number on screen is recomputed from state, so totals, bars and charts always agree. */
(function(){
var VC={PASS:'p',HELD:'h',BLOCK:'b'};
var pill=function(v){return '<span class="pill '+VC[v]+'">'+v+'</span>'};
var CHECKS=['Scope','Idempotency','Cost, rate & caps','Reversibility','Cascade radius','Semantic effect','Authority'];
var ICON={ok:'✓',warn:'!',fail:'✕'};
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
var LOC={es:'es-ES',nl:'nl-NL',de:'de-DE'}[(document.documentElement.lang||'').slice(0,2)]||'en-US';
function fmt(n){return Math.round(n).toLocaleString(LOC)}
function donut(parts,size,label,sub){
  var r=size/2-12,c=2*Math.PI*r,off=0,s='<svg viewBox="0 0 '+size+' '+size+'" class="dn" role="img" aria-label="'+label+' '+sub+'"><g transform="rotate(-90 '+size/2+' '+size/2+')">';
  var tot=parts.reduce(function(a,p){return a+p[0]},0)||1;
  parts.forEach(function(p){var l=p[0]/tot*c;if(l>0)s+='<circle cx="'+size/2+'" cy="'+size/2+'" r="'+r+'" fill="none" stroke="'+p[1]+'" stroke-width="14" stroke-dasharray="'+l+' '+(c-l)+'" stroke-dashoffset="'+(-off)+'"/>';off+=l});
  return s+'</g><text x="50%" y="48%" text-anchor="middle" class="dnv">'+label+'</text><text x="50%" y="62%" text-anchor="middle" class="dns">'+sub+'</text></svg>';
}
function frame(title,body){return '<div class="dh"><span class="dt r"></span><span class="dt y"></span><span class="dt g"></span><b>'+title+'</b><em>Illustrative demonstration · synthetic data</em></div><div class="db">'+body+'</div>';}

/* ---------- Governance ---------- */
var GOV=[
 ['Claims agent','Refund $480 after settlement window closed','Claims system','HELD',['ok','ok','ok','warn','ok','ok','warn'],'Outside the refund window. Routed to a named claims manager for approval.'],
 ['Support agent','Update delivery address on open order','CRM','PASS',['ok','ok','ok','ok','ok','ok','ok'],'All seven checks met policy. Executed and recorded.'],
 ['Collections agent','Send 4th payment reminder within 24 hours','Messaging gateway','BLOCK',['ok','fail','ok','ok','ok','ok','ok'],'Duplicate of an action already taken. Refused and recorded.'],
 ['Treasury agent','Transfer 250,000 between accounts','Core banking','HELD',['ok','ok','warn','warn','warn','ok','warn'],'Above the single-transfer cap. Held for two named approvers.'],
 ['Procurement agent','Create purchase order for 1,200 units','ERP','PASS',['ok','ok','ok','ok','ok','ok','ok'],'Within limits and supplier policy. Executed and recorded.'],
 ['Onboarding agent','Activate merchant before KYB is complete','Merchant platform','BLOCK',['fail','ok','ok','warn','ok','fail','ok'],'Operation does not match its declared purpose. Refused and recorded.'],
 ['Booking agent','Reschedule appointment to next available slot','Scheduler','PASS',['ok','ok','ok','ok','ok','ok','ok'],'Reversible and in scope. Executed and recorded.']
];
function gov(root){
  var S={sel:0,n:{PASS:912,HELD:71,BLOCK:17},bars:[34,27,21,18,15,11,9],rec:0,sub:{},lat:[1.2,1.4,1.1,1.6,1.3,1.9,1.4,1.2,1.5,1.3,1.8,1.4,1.2,1.7,1.3,1.4,1.1,1.5],last:null};
  // bars index order: Authority, Cost, Idempotency, Scope, Reversibility, Semantic, Cascade
  var BN=[['Authority',6,'#8B6CF0'],['Cost, rate & caps',2,'#E0A21B'],['Idempotency',1,'#3B82F6'],['Scope',0,'#1FA67A'],['Reversibility',3,'#D9534F'],['Semantic effect',5,'#12303A'],['Cascade radius',4,'#6AA6B5']];
  function submit(i){
    var g=GOV[i],again=!!S.sub[i],v=g[3],ck=g[4].slice(),msg=g[5];
    if(again&&v==='PASS'){v='BLOCK';ck=['ok','fail','ok','ok','ok','ok','ok'];msg='Repeat of an action that already ran. Refused by the idempotency check and recorded.';}
    else if(again){msg=msg+' Submitted again: the same verdict is recorded again.';}
    S.sub[i]=true;S.n[v]++;S.rec++;
    BN.forEach(function(b,k){if(ck[b[1]]!=='ok')S.bars[k]++});
    S.lat.push(+(1.0+((S.rec*7)%9)/10).toFixed(1));if(S.lat.length>18)S.lat.shift();
    S.last={i:i,v:v,ck:ck,msg:msg};render();
  }
  function render(){
    var tot=S.n.PASS+S.n.HELD+S.n.BLOCK,mx=5,pts=S.lat.map(function(v,i){return (i*(240/(S.lat.length-1))).toFixed(1)+','+(70-v/mx*60).toFixed(1)}).join(' ');
    var avg=S.lat.reduce(function(a,b){return a+b},0)/S.lat.length;
    var rows=GOV.map(function(g,i){return '<button class="row'+(i===S.sel?' on':'')+'" data-i="'+i+'"><span class="t">'+g[0]+'</span><span class="a">'+g[1]+'</span><span class="s">'+g[2]+'</span>'+pill(g[3])+'</button>'}).join('');
    var g=GOV[S.sel],shown=(S.last&&S.last.i===S.sel)?S.last:{v:g[3],ck:g[4],msg:g[5]},bm=Math.max.apply(null,S.bars);
    root.innerHTML=frame('Governance console',
     '<div class="kp"><div class="k p"><small>PASS</small><b>'+fmt(S.n.PASS)+'</b><i>executed and recorded</i></div><div class="k h"><small>HELD</small><b>'+fmt(S.n.HELD)+'</b><i>sent to named approvers</i></div><div class="k b"><small>BLOCK</small><b>'+fmt(S.n.BLOCK)+'</b><i>refused, fail closed</i></div><div class="k t"><small>Check latency</small><b>&lt; 5 ms</b><i>avg about '+avg.toFixed(1)+' ms</i></div></div>'+
     '<div class="g3"><div class="pn"><h4>Proposed actions <small>pick one, then submit</small></h4><div class="rows">'+rows+'</div></div>'+
     '<div class="pn"><h4>Seven checks <small>'+g[0]+'</small></h4><p class="ac">'+g[1]+'<br><span>→ '+g[2]+'</span></p><ul class="ck">'+CHECKS.map(function(c,k){return '<li class="'+shown.ck[k]+'"><b>'+ICON[shown.ck[k]]+'</b>'+c+'</li>'}).join('')+'</ul><div class="vd '+VC[shown.v]+'">'+pill(shown.v)+'<p>'+shown.msg+'</p></div>'+
     '<div class="act"><button class="go" data-go>Submit this action to the engine</button></div><p class="ev">'+(S.rec?'Evidence records written this session: '+S.rec+' (hash-chained).':'Each submission writes a hash-chained evidence record.')+'</p></div>'+
     '<div class="pn"><h4>Outcome mix <small>'+fmt(tot)+' actions</small></h4><div class="cen">'+donut([[S.n.PASS,'#1FA67A'],[S.n.HELD,'#E0A21B'],[S.n.BLOCK,'#D9534F']],150,fmt(tot),'actions')+'</div>'+
     '<p class="lg2"><i style="background:#1FA67A"></i>PASS '+(S.n.PASS/tot*100).toFixed(1)+'% <i style="background:#E0A21B"></i>HELD '+(S.n.HELD/tot*100).toFixed(1)+'% <i style="background:#D9534F"></i>BLOCK '+(S.n.BLOCK/tot*100).toFixed(1)+'%</p>'+
     '<h4 style="margin-top:14px">Held or blocked by check</h4>'+BN.map(function(b,k){return '<div class="br"><span>'+b[0]+'</span><i><u style="width:'+(S.bars[k]/bm*100).toFixed(1)+'%;background:'+b[2]+'"></u></i><b>'+S.bars[k]+'</b></div>'}).join('')+
     '<h4 style="margin-top:14px">Decision latency <small>ms, limit 5</small></h4><svg viewBox="0 0 240 76" class="sp" role="img" aria-label="Latency stays well below the 5 millisecond limit"><line x1="0" y1="10" x2="240" y2="10" stroke="#D9534F" stroke-dasharray="3 3"/><polyline points="'+pts+'" fill="none" stroke="#1FA67A" stroke-width="2.4" stroke-linejoin="round"/></svg></div></div>');
    root.querySelectorAll('.row').forEach(function(b){b.addEventListener('click',function(){S.sel=+b.dataset.i;S.last=null;render()})});
    root.querySelector('[data-go]').addEventListener('click',function(){submit(S.sel)});
  }
  render();
}

/* ---------- Merchant onboarding ---------- */
function onboard(root){
  var NM=['Apply','Collect','Validate','Review','Approve','Activate'],COL=['#3B82F6','#6AA6B5','#1FA67A','#E0A21B','#8B6CF0','#12303A'];
  var START=[128,121,109,84,71,66];
  var CASES=[['Sample Merchant A',2,'92%','eKYB passed'],['Sample Merchant B',3,'100%','Compliance review'],['Sample Merchant C',1,'58%','Documents requested'],['Sample Merchant D',4,'100%','Awaiting approver'],['Sample Merchant E',5,'100%','Provisioned'],['Sample Merchant F',2,'87%','Screening in progress'],['Sample Merchant G',0,'20%','Application started']];
  var BASE=START.map(function(v,s){return v-CASES.filter(function(c){return c[1]>=s}).length});
  var S={sel:2,st:CASES.map(function(c){return c[1]})};
  var DOC=[[71,'#1FA67A'],[18,'#3B82F6'],[8,'#E0A21B'],[3,'#8B6CF0']];
  function reached(s){return BASE[s]+S.st.filter(function(x){return x>=s}).length}
  function render(){
    var R=NM.map(function(_,s){return reached(s)}),rate=R[5]/R[0];
    var list=CASES.map(function(c,i){return {c:c,i:i,s:S.st[i]}}).filter(function(o){return o.s===S.sel});
    root.innerHTML=frame('Merchant onboarding',
     '<div class="g2"><div class="pn"><h4>Journey <small>click a stage</small></h4>'+NM.map(function(n,i){return '<button class="fn'+(i===S.sel?' on':'')+'" data-s="'+i+'"><span>'+n+'</span><i><u style="width:'+(R[i]/R[0]*100).toFixed(1)+'%;background:'+COL[i]+'"></u></i><b>'+R[i]+'</b></button>'}).join('')+
     '<h4 style="margin-top:16px">eKYC / eKYB checks</h4><ul class="ck"><li class="ok"><b>✓</b>ID document verified</li><li class="ok"><b>✓</b>Face match</li><li class="ok"><b>✓</b>Business registration matched</li><li class="warn"><b>!</b>Beneficial owner pending</li><li class="ok"><b>✓</b>Screening complete</li></ul></div>'+
     '<div class="pn"><h4>Cases at '+NM[S.sel]+' <small>'+list.length+' shown</small></h4><div class="tb">'+(list.length?list.map(function(o){return '<div class="tr"><b>'+o.c[0]+'</b><span>'+o.c[2]+' docs</span><em>'+o.c[3]+'</em>'+(o.s<5?'<button class="sm" data-adv="'+o.i+'">Advance → '+NM[o.s+1]+'</button>':'<span class="pill p">Live</span>')+'</div>'}).join(''):'<p class="ev">No sample cases at this stage. Pick another stage.</p>')+'</div>'+
     '<div class="two"><div class="cen">'+donut(DOC,120,'97%','classified')+'<small>Document types recognized</small></div>'+
     '<div class="cen">'+donut([[R[5],'#12303A'],[R[3]-R[5],'#E0A21B'],[R[0]-R[3],'#D9534F']],120,Math.round(rate*100)+'%','activated')+'<small>'+R[5]+' of '+R[0]+' applications live</small></div></div></div></div>');
    root.querySelectorAll('.fn').forEach(function(b){b.addEventListener('click',function(){S.sel=+b.dataset.s;render()})});
    root.querySelectorAll('[data-adv]').forEach(function(b){b.addEventListener('click',function(){var i=+b.dataset.adv;if(S.st[i]<5)S.st[i]++;render()})});
  }
  render();
}

/* ---------- Risk OS ---------- */
function risk(root){
  var SEC=[['Commercial real estate',200,60,'#3B82F6'],['Manufacturing',120,26,'#1FA67A'],['Retail & trade',90,15,'#E0A21B'],['Logistics',80,12,'#8B6CF0'],['Energy',100,12,'#12303A']];
  var Q=[['Credit memo · Borrower A','Commercial real estate',0,18],['Credit memo · Borrower B','Manufacturing',1,9],['Credit memo · Borrower C','Energy',4,14],['Credit memo · Borrower D','Retail & trade',2,6]];
  var D=Q.map(function(){return null});
  function render(){
    var exp=SEC.map(function(s,k){return s[2]+Q.reduce(function(a,q,i){return a+(D[i]==='PASS'&&q[2]===k?q[3]:0)},0)});
    var tot=exp.reduce(function(a,b){return a+b},0),lim=SEC.reduce(function(a,s){return a+s[1]},0);
    var park=Q.reduce(function(a,q,i){return a+(D[i]==='HELD'?q[3]:0)},0),dec=Q.reduce(function(a,q,i){return a+(D[i]==='BLOCK'?q[3]:0)},0),appr=Q.reduce(function(a,q,i){return a+(D[i]==='PASS'?q[3]:0)},0);
    var top=Math.max.apply(null,exp)/tot,over=SEC.some(function(s,k){return exp[k]/s[1]>=0.9});
    var CV=[['Leverage','ok'],['Interest cover','ok'],['Liquidity','warn'],['Current ratio','ok'],['Collateral cover','ok'],['Concentration',top>0.5?'warn':'ok'],['Reporting','ok'],['Rating','fail'],['Sector limit',over?'fail':'ok']];
    var qh=Q.map(function(q,i){return '<div class="qi" data-i="'+i+'"><div><b>'+q[0]+'</b><small>'+q[1]+' · new facility $'+q[3]+'M · references attached</small></div><div class="qb"><button data-v="PASS" class="'+(D[i]==='PASS'?'sel p':'')+'">Pass</button><button data-v="HELD" class="'+(D[i]==='HELD'?'sel h':'')+'">Park</button><button data-v="BLOCK" class="'+(D[i]==='BLOCK'?'sel b':'')+'">Block</button></div><p class="sn">'+(D[i]?'Frozen approval snapshot saved · '+({PASS:'Pass',HELD:'Park',BLOCK:'Block'})[D[i]]+' recorded against a named approver':'')+'</p></div>'}).join('');
    root.innerHTML=frame('Risk OS',
     '<div class="kp"><div class="k t"><small>Total exposure</small><b>$'+fmt(tot)+'M</b><i>'+(tot/lim*100).toFixed(1)+'% of $'+lim+'M limits</i></div><div class="k p"><small>Approved this session</small><b>$'+appr+'M</b><i>added to exposure</i></div><div class="k h"><small>Parked</small><b>$'+park+'M</b><i>awaiting a decision</i></div><div class="k b"><small>Blocked</small><b>$'+dec+'M</b><i>not added</i></div></div>'+
     '<div class="g3"><div class="pn"><h4>Portfolio exposure <small>% of sector limit</small></h4>'+SEC.map(function(s,k){var p=exp[k]/s[1];return '<div class="br"><span>'+s[0]+'</span><i><u style="width:'+Math.min(p*100,100).toFixed(1)+'%;background:'+s[3]+'"></u></i><b>'+(p*100).toFixed(0)+'%</b></div>'}).join('')+
     '<div class="cen" style="margin-top:12px">'+donut(SEC.map(function(s,k){return [exp[k],s[3]]}),130,'$'+fmt(tot)+'M','exposure')+'</div><p class="ev">Donut shows each sector’s share of total exposure. Concentration flags above 50% in one sector.</p></div>'+
     '<div class="pn"><h4>Covenant monitor</h4><div class="cv">'+CV.map(function(c){return '<div class="'+c[1]+'"><b>'+ICON[c[1]]+'</b>'+c[0]+'</div>'}).join('')+'</div><p class="ev">Eleven agents prepare credit work. Eight support insurance lifecycle work.</p></div>'+
     '<div class="pn"><h4>Approval queue <small>humans decide</small></h4>'+qh+'</div></div>');
    root.querySelectorAll('.qi').forEach(function(q){q.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){D[+q.dataset.i]=b.dataset.v;render()})})});
  }
  render();
}

/* ---------- Workflow ---------- */
function flow(root){
  var L=(root.dataset.labels||'Intake|Qualify|Dispatch|Deliver|Bill').split('|'),C=['#3B82F6','#6AA6B5','#1FA67A','#8B6CF0','#12303A','#E0A21B'];
  var N=[212,187,164,151,149,140];
  var ex=[['Out-of-policy request','HELD'],['Missing approval','HELD'],['Record mismatch','HELD'],['Duplicate request','BLOCK']];
  root.innerHTML=frame('Workflow view',
   '<div class="stg">'+L.map(function(l,i){return '<div class="sg" style="--c:'+C[i%C.length]+'"><small>'+(i+1)+'</small><b>'+l+'</b><i>'+N[i%N.length]+' handled</i></div>'}).join('')+'</div>'+
   '<div class="g2"><div class="pn"><h4>Exceptions routed to your team</h4>'+ex.map(function(e){return '<div class="tr"><b>'+e[0]+'</b><span>with supporting records</span>'+pill(e[1])+'</div>'}).join('')+'</div>'+
   '<div class="pn"><h4>Where time is saved <small>illustration</small></h4>'+L.map(function(l,i){var w=[78,64,52,70,58][i%5];return '<div class="br"><span>'+l+'</span><i><u style="width:'+w+'%;background:'+C[i%C.length]+'"></u></i><b>'+w+'%</b></div>'}).join('')+'</div></div>');
}

/* ---------- Agent builder canvas ---------- */
function builder(root){
  var ND=[
   ['Trigger','Customer email received','Starts the agent when a message arrives in the shared inbox.','Input: email, attachments\nOutput: message object'],
   ['Knowledge','Approved policy library','Reads only the documents your team has approved for this agent.','Sources: refund policy v7, SLA terms\nAccess: read only'],
   ['Decision','Is this a refund request?','Classifies the request and checks it against policy thresholds.','Branch A: refund under $500\nBranch B: needs a person'],
   ['Tool','CRM: create case','Calls the CRM tool bound to this agent, with a summary and priority.','Binding: CRM.create_case\nScope: this agent only'],
   ['Human approval','Manager approval','Holds the action for a named approver when policy requires it.','Approver: claims manager\nRecorded: who, when, why'],
   ['Outcome','Case updated and recorded','Writes the result back and stores the full step history.','Result: case #A-2941 updated\nHistory: 6 steps recorded']];
  var LOG=['Trigger: email received','Knowledge: 2 approved documents read','Decision: refund request under policy threshold','Tool: CRM case created with summary and priority','Human approval: routed to claims manager','Outcome: case updated, 6 steps recorded'];
  var S={sel:0,view:'visual',run:-1};
  var CODE='# Python node: same agent, code view\ndef decide(msg, policy):\n    intent = classify(msg.text)\n    if intent == "refund" and msg.amount <= policy.auto_limit:\n        return Route("tool", "crm.create_case")\n    return Route("human_approval", "claims_manager")\n';
  var timer=null;
  function render(){
    var nodes=ND.map(function(n,i){return '<button class="nd'+(i===S.sel?' on':'')+(S.run>=i?' done':'')+(S.run===i?' now':'')+'" data-i="'+i+'"><small>'+(i+1)+' · '+n[0]+'</small><b>'+n[1]+'</b></button>'}).join('<span class="ar" aria-hidden="true">→</span>');
    var n=ND[S.sel];
    root.innerHTML=frame('Enterprise Agent Builder Studio',
     '<div class="bt"><div class="tabs sm2" role="tablist"><button role="tab" aria-selected="'+(S.view==='visual')+'" data-v="visual">Visual canvas</button><button role="tab" aria-selected="'+(S.view==='code')+'" data-v="code">Code view</button></div><button class="go" data-run>'+(S.run>=0&&S.run<ND.length-1?'Running…':'Run simulation')+'</button></div>'+
     '<div class="g2b"><div class="pn">'+(S.view==='visual'?'<h4>Workflow <small>click a step</small></h4><div class="cnv">'+nodes+'</div>':'<h4>Python node <small>same agent</small></h4><pre class="code">'+esc(CODE)+'</pre>')+
     '<h4 style="margin-top:14px">Tool bindings <small>45 pre-built MCP actions</small></h4><div class="chips2"><span>SAP</span><span>Salesforce</span><span>Oracle</span><span>Core banking</span><span>REST endpoints</span><span>Internal databases</span></div></div>'+
     '<div class="pn"><h4>Step properties</h4><p class="ac"><b>'+n[0]+'</b><br>'+n[1]+'</p><p class="ev" style="font-style:normal">'+n[2]+'</p><pre class="code sm3">'+esc(n[3])+'</pre>'+
     '<h4 style="margin-top:14px">Simulation log <small>test before you deploy</small></h4><ol class="slog">'+(S.run>=0?LOG.slice(0,S.run+1).map(function(l,i){return '<li><em>00:0'+i+'</em>'+l+'</li>'}).join(''):'<li class="mut">Press Run simulation to step through the agent without touching a live system.</li>')+'</ol></div></div>');
    root.querySelectorAll('.nd').forEach(function(b){b.addEventListener('click',function(){S.sel=+b.dataset.i;render()})});
    root.querySelectorAll('[data-v]').forEach(function(b){b.addEventListener('click',function(){S.view=b.dataset.v;render()})});
    root.querySelector('[data-run]').addEventListener('click',function(){
      if(timer)clearInterval(timer);S.run=0;S.sel=0;render();
      timer=setInterval(function(){if(S.run<ND.length-1){S.run++;S.sel=S.run;render()}else{clearInterval(timer);timer=null;render()}},650);
    });
  }
  render();
}


/* ---------- Voice operations console ---------- */
function voice(root){
  var K=[['Calls answered','1,284','98.2% answer rate'],['Missed calls recovered','96','followed up in minutes'],['Appointments booked','312','after calls and texts'],['Handed to staff','141','with a summary']];
  var Q=[['9:02','New patient: implant consultation','Booked','p'],['9:05','Billing question: estimate','Callback task','h'],['9:11','Reschedule hygiene visit','Rescheduled','p'],['9:14','Patient reports severe pain','Urgent guidance, staff paged','h'],['9:20','Asks for a diagnosis','Declined, routed to clinician','b'],['9:26','Opt-out request','Opted out, outreach stopped','b']];
  var R=[['Front desk',42],['Treatment coordinator',23],['Billing',18],['Clinical line',9],['Voicemail overflow',8]];
  var C=['#3B82F6','#6AA6B5','#1FA67A','#8B6CF0','#E0A21B'];
  root.innerHTML=frame('Voice operations console',
   '<div class="stg">'+K.map(function(k,i){return '<div class="sg" style="--c:'+C[i]+'"><small>'+(i+1)+'</small><b>'+k[1]+' '+k[0].toLowerCase()+'</b><i>'+k[2]+'</i></div>'}).join('')+'</div>'+
   '<div class="g2"><div class="pn"><h4>Live call log</h4>'+Q.map(function(q){return '<div class="tr"><b>'+q[0]+'</b><span style="text-align:left">'+q[1]+'</span><span class="pill '+q[3]+'">'+q[2]+'</span></div>'}).join('')+'</div>'+
   '<div class="pn"><h4>Where calls were routed <small>illustration</small></h4>'+R.map(function(r,i){return '<div class="br"><span>'+r[0]+'</span><i><u style="width:'+r[1]*2+'%;background:'+C[i%5]+'"></u></i><b>'+r[1]+'%</b></div>'}).join('')+'</div></div>');
}
var M={gov:gov,onboard:onboard,risk:risk,flow:flow,builder:builder,voice:voice};
document.querySelectorAll('[data-dash]').forEach(function(r){var f=M[r.dataset.dash];if(f)f(r)});
document.querySelectorAll('[data-tabs]').forEach(function(t){
  var bs=t.querySelectorAll('[role=tab]'),ps=t.querySelectorAll('[role=tabpanel]');
  bs.forEach(function(b,i){b.addEventListener('click',function(){bs.forEach(function(x,j){x.setAttribute('aria-selected',j===i);ps[j].hidden=j!==i})})});
});
})();
