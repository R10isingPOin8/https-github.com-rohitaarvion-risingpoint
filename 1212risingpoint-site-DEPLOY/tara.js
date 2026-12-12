var LPX=function(u){var l=(document.documentElement.lang||'').slice(0,2);return /^(es|nl|de)$/.test(l)&&!/^\/(tools|assets)/.test(u)?'/'+l+(u==='/'?'/':u):u};
/* Ask Tara: scripted, no-cost assistant. Answers from a fixed knowledge base in the browser.
   Voice = the visitor's browser speech synthesis (no provider, no tokens). Edit KB below to change answers. */
(function(){
  var fab=document.getElementById('tara-fab'),panel=document.getElementById('tara-panel');
  if(!fab||!panel)return;
  var log=document.getElementById('tara-log'),form=document.getElementById('tara-form'),inp=document.getElementById('tara-in'),
      chips=document.getElementById('tara-chips'),vox=document.getElementById('tara-voice'),mic=document.getElementById('tara-mic');
  var CTA=' For a live demo in your industry, write to us at sales-solution@risingpoint.io or use the contact page.';
  var L={
   plat:['Platform overview','/platform'],ab:['Agent Builder Studio','/products/agent-builder'],tara:['Tara voice and conversational AI','/products/tara'],ipa:['Intelligent Process Automation','/products/process-automation'],
   fin:['Fintech, Payments and Banking Infrastructure','/products/fintech'],ros:['Risk OS','/products/risk-os'],ins:['Insurance Engagement and Workflow','/products/insurance'],gov:['AI Governance Engine','/products/governance-engine'],proc:['Supply Chain and Procurement AI','/products/procurement'],
   fs:['Financial Services','/industries/financial-services'],pay:['Payments and Merchant Services','/industries/fintech-payments'],bank:['Banking','/industries/banking'],insi:['Insurance','/industries/insurance'],hc:['Healthcare','/industries/healthcare'],
   log:['Logistics','/industries/logistics'],trn:['Transportation','/industries/transportation'],auto:['Automotive','/industries/automotive'],en:['Energy','/industries/energy'],mfg:['Manufacturing','/industries/manufacturing'],ret:['Retail and E-commerce','/industries/retail'],ge:['Global Enterprises','/industries/global-enterprises'],
   tools:['All 14 free tools','/tools'],dscr:['DSCR calculator','/tools/dscr-calculator'],ltv:['LTV calculator','/tools/ltv-calculator'],cov:['Covenant headroom','/tools/covenant-headroom-calculator'],tier:['AI agent risk tier','/tools/ai-agent-risk-tier-calculator'],auth:['AI agent authority checker','/tools/ai-agent-authority-checker'],exam:['Examiner readiness checklist','/tools/ai-agent-examiner-readiness-checklist'],cost:['Runaway cost calculator','/tools/ai-agent-runaway-cost-calculator'],
   sec:['Security and trust','/security'],priv:['Privacy and cookies','/privacy'],terms:['Terms and disclaimer','/terms'],contact:['Contact us','/contact'],faq:['FAQ','/faq'],clients:['Clients and case studies','/case-studies#clients'],story:['Our story','/company/story'],team:['Leadership','/company/team'],
   idk:['Intelligent Drilling Knowledge','/industries/energy/intelligent-drilling-knowledge'],wt:['WellTwin Intelligence','/industries/energy/welltwin-intelligence'],basin:['Basin AI Column Height','/industries/energy/basin-ai-column-height']
  };
  function lk(){return Array.prototype.slice.call(arguments).map(function(k){return L[k]})}
  var KB=[
   {k:['about risingpoint','about rising point','who are you','about you','about us','who is risingpoint','what is risingpoint','tell me about','who we are','company','story','founded','history'],
    a:"I'm Tara, RisingPoint's AI assistant. RisingPoint builds enterprise AI agents, workflow automation, fintech systems and governed action infrastructure for regulated operations. We began with a pilot for a large American insurance group and grew from there, with teams in the UAE and Malaysia.",l:lk('story','team','clients')},
   {k:['leader','team','founder','ceo','who runs','management'],a:"You can meet the leadership team, with their backgrounds, on the leadership page.",l:lk('team','story')},
   {k:['product','what do you build','what do you do','offer','solutions','portfolio','platform'],
    a:"We have eight product lines: the Enterprise Agent Builder Studio, Tara voice and conversational AI, Intelligent Process Automation, Fintech and Payments infrastructure, Risk OS, Insurance engagement, the AI Governance Engine, and Supply Chain and Procurement AI. Pick one to read more.",l:lk('plat','ab','tara','fin','gov','ros')},
   {k:['governance','policy','pass','held','block','seven checks','deterministic','guardrail','runtime'],
    a:"The AI Governance Engine checks every action an AI agent proposes before it reaches your systems. Seven deterministic checks run on each action: scope, repeat actions, cost and rate caps, reversibility, cascade radius, semantic effect and authority. The result is PASS, HELD for a named approver, or BLOCK, and each decision is recorded. No AI model sits in the decision path.",l:lk('gov','auth','cost','tier')},
   {k:['risk os','credit memo','treasury','underwriting','covenant'],
    a:"Risk OS prepares risk analysis for banking and insurance, such as credit memos, treasury checks and insurance workflows, and routes every consequential decision to a named human expert. It is not autonomous approval. You can try the interactive Pass, Park and Block console on its page.",l:lk('ros','bank','dscr','cov')},
   {k:['agent builder','build agents','builder','canvas','mcp','orchestrat','simulat'],
    a:"The Enterprise Agent Builder Studio lets you design, simulate and orchestrate multi-step agents on one canvas, with approved tool bindings, human approval points and recorded outcomes. Tara voice and conversational AI is a separate product line.",l:lk('ab','tara','gov')},
   {k:['tara','voice','chat','whatsapp','channel','conversational','speak to data','ask data'],
    a:"Tara is our voice and conversational AI. It works across voice, web chat, WhatsApp, SMS, email and other messaging channels, keeps context, uses only knowledge you approve, can answer questions about company data in plain language, and hands over to a person with the full conversation when needed.",l:lk('tara','hc','insi')},
   {k:['process automation','automate','reconciliation','purchase to pay','p2p','workflow'],
    a:"Intelligent Process Automation applies to any workflow your business runs, such as reconciliation, purchase-to-pay, onboarding and eKYC, with a person approving where policy requires and results measured against your own baseline.",l:lk('ipa','proc','ab')},
   {k:['merchant','onboarding','ekyc','ekyb','kyc','kyb'],
    a:"Merchant Onboarding AI connects application intake, document checks, eKYC and eKYB screening, compliance review and controlled activation in one workflow, and the same approach works for retail banking onboarding. In one live payments deployment, RisingPoint reports onboarding up to 5x faster, with success rates of 85% and above. Results vary by deployment.",l:lk('fin','pay','fs')},
   {k:['payment','fintech','duitnow','settlement','paynet','iso 8583','virtual card','collections','fraud'],
    a:"Our fintech work covers settlement platforms, payment rails including PayNet RPP and DuitNow QR, ISO 8583 gateways, neo-banking, AI collections, fraud and risk AI, virtual cards, and KYC and KYB.",l:lk('fin','pay','fs')},
   {k:['procurement','supply chain','invoice','3-way','forecast','supplier'],
    a:"Supply Chain and Procurement AI covers demand forecasting, supplier risk, safety stock, replenishment, 3-way invoice matching and dispute handling, with multi-model checks and human review where scores disagree.",l:lk('proc','mfg','log')},
   {k:['insurance','claims','policy service','subrogation','insurer','naic'],
    a:"For insurers we support claims triage, underwriting support, policy service and distribution, with authority limits and humans deciding. The NAIC adopted its AI model bulletin in December 2023, and each state decides whether to adopt it; check your state before you rely on it.",l:lk('insi','ins','ros','auth')},
   {k:['bank','banking','credit union','lender','occ','fdic','federal reserve','csbs','examiner','model risk','regulat'],
    a:"For banks and lenders we help keep AI agents inside your limits and show examiners how. On 17 April 2026 the OCC, Federal Reserve and FDIC revised model risk guidance, excluding generative and agentic AI from its scope. On 16 September 2026 the CSBS released an optional AI supervisory framework for state examiners. Sources are on the Banking page.",l:lk('bank','exam','tier','gov')},
   {k:['calculator','tool','free tool','dscr','ltv','debt yield','leverage','cash flow','expected loss','charge-off','charge off','headroom','blast radius','approval load','runaway','risk tier','authority checker','checklist'],
    a:"We offer 14 free calculators: eight credit ratios for lenders (DSCR, LTV, debt yield, leverage, global cash flow, covenant headroom, expected loss and net charge-off rate) and six AI agent control tools. Nothing you enter is stored or sent.",l:lk('tools','dscr','tier','auth','exam')},
   {k:['healthcare','patient','appointment','hospital','clinic'],a:"In healthcare, Tara supports appointments, intake, referrals and post-discharge check-ins inside provider-approved boundaries, with escalation to people. It does not diagnose or prescribe.",l:lk('hc','tara')},
   {k:['logistics','warehouse','3pl','shipping','freight','transportation','dispatch','carrier'],a:"For logistics and transportation we handle booking enquiries, dispatch exceptions, inventory discrepancies and invoice matching with controlled workflows.",l:lk('log','trn','proc')},
   {k:['automotive','dealer','oem','vehicle','car','warranty'],a:"For automotive we support dealer sales and service enquiries, appointment booking, and OEM operations such as connecting legacy mainframes to dealers without downtime.",l:lk('auto','trn')},
   {k:['energy','oil','drilling','well','basin','seismic'],a:"In energy we offer three solution designs: an Intelligent Drilling Knowledge Platform, WellTwin Intelligence for producing wells, and Basin AI column height prediction.",l:lk('en','idk','wt','basin')},
   {k:['retail','ecommerce','e-commerce','order status','inventory'],a:"For retail and e-commerce we connect customer support, order status, replenishment, invoice verification and distribution routing to your existing systems.",l:lk('ret','proc')},
   {k:['manufactur','factory'],a:"For manufacturing we apply governed automation to supplier records, purchase-to-pay, reconciliation and exceptions.",l:lk('mfg','proc')},
   {k:['enterprise','multi-division','global'],a:"For global enterprises we coordinate multi-division operations with governed automation, knowledge retrieval and integrations.",l:lk('ge','plat')},
   {k:['industry','industries','sector','who do you serve','serve'],
    a:"We serve financial services, payments, banking, insurance, healthcare, logistics, transportation, automotive, energy, manufacturing, retail and global enterprises. Tell me yours and I'll point you to the right page.",l:lk('fs','bank','insi','hc','log','auto')},
   {k:['client','customer','testimonial','reference','boost connect','case study','who uses'],a:"Our clients include financial, insurance, retail and enterprise organizations. Case studies and client statements are on the case studies page.",l:lk('clients','story')},
   {k:['secur','safe','protect','encrypt','compliance','gdpr','pdpa','pci','soc','certif','aes','tls'],
    a:"Data is encrypted with AES-256 at rest and TLS 1.3 in transit. SOC 2 certification is in progress (no report issued yet), and our controls are aligned with GDPR, PDPA and PCI DSS practices. The Governance Engine and a security proxy add action-level controls. For a specific assurance your procurement team needs, send us the questionnaire.",l:lk('sec','gov','priv')},
   {k:['sovereign','in-country','residency','where is my data','where is data','data stored','stored','storage','cloud','vpc','on-prem','air'],
    a:"You choose where it runs: your own VPC on AWS, Azure or Google Cloud, a sovereign in-country cloud, or a fully air-gapped on-premise setup. Data is stored on your side, in the country you choose, not on ours.",l:lk('sec')},
   {k:['customer data','train','privacy','use my data','cookie','personal data'],
    a:"We do not use customer data for any purpose beyond the terms and agreement we have with you, and enterprise data is not used to train public models. Our privacy policy explains how this website handles personal data and cookies.",l:lk('priv','sec')},
   {k:['terms','legal','disclaimer','governing law','entity','llc','sdn','registered','address','where are you','office','location','uae','malaysia','sharjah','kuala lumpur'],
    a:"RisingPoint operates through Rising Point LLC in the United Arab Emirates and RisingPoint Technologies Sdn Bhd in Malaysia. Registration details and addresses are in the privacy policy and terms.",l:lk('priv','terms','contact')},
   {k:['price','cost','pricing','how much','pilot','trial','start','get started'],
    a:"Pricing depends on scope, so we start with one workflow: map the process, the limits and the approvals together, then test with the agent watched first. Tell us about your bottleneck and we will respond.",l:lk('contact','tools')},
   {k:['faq','question','help'],a:"Common questions are answered in the FAQ, and I can take you to any page. Try asking about a product, an industry, security or the free tools.",l:lk('faq','plat','tools')},
   {k:['demo','talk','contact','human','sales','speak','meeting','email','phone','call'],
    a:"I'd love to connect you with the team. Write to sales-solution@risingpoint.io or use the contact page for a live demo in your industry.",l:lk('contact')}
  ];
  var LG=(document.documentElement.lang||'en').slice(0,2),TI=(window.TARAI||{})[LG];
  function nz(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
  if(TI){Object.keys(TI.L).forEach(function(k){if(L[k])L[k][0]=TI.L[k]});KB.forEach(function(e,i){e.a=TI.a[i];e.k=e.k.concat(TI.k[i])})}
  KB.forEach(function(e){e.k=e.k.map(nz)});
  var NAVW=['take me','go to','open','show me','navigate','where can i find','link to','page for'].concat(TI?TI.navw:[]);
  var FALL=TI?TI.fall:"I can help with RisingPoint's products, industries, free tools, security and how to reach us. Here are good places to start. For anything else, write to sales-solution@risingpoint.io.";
  function add(who,txt,links){var d=document.createElement('div');d.className='m '+who;d.textContent=txt;
    if(links&&links.length){var w=document.createElement('div');w.className='tl';links.forEach(function(x){var u=LPX(x[1]);var a=document.createElement('a');a.href=u;a.textContent=x[0]+' →';w.appendChild(a)});d.appendChild(w)}
    log.appendChild(d);log.scrollTop=log.scrollHeight;}
  function answer(q){
    q=nz(q);var best=null,sc=0;
    KB.forEach(function(e){var s=0;e.k.forEach(function(w){if(q.indexOf(w)>-1)s+=w.length});if(s>sc){sc=s;best=e}});
    if(best&&NAVW.some(function(w){return q.indexOf(w)>-1})&&best.l)return {a:TI?TI.here:"Here you go.",l:best.l.slice(0,3)};
    return best?{a:best.a,l:best.l,about:best===KB[0]}:{a:FALL,l:lk('plat','tools','fs','contact')};
  }
  var voice=null;
  function score(x){var n=x.name,sc=0;
    if(/natural|neural|online/i.test(n))sc+=60;if(/premium|enhanced|siri/i.test(n))sc+=50;
    if(/google/i.test(n))sc+=30;if(/(Aria|Jenny|Sonia|Libby|Natasha|Ava|Samantha|Karen|Moira)/i.test(n)&&/natural|online|premium|enhanced/i.test(n))sc+=40;
    if(/^(Samantha|Ava|Allison|Serena|Jenny|Aria|Libby|Sonia|Joanna|Karen|Moira|Zoe)/i.test(n.replace(/^(Microsoft|Google)\s+/i,'')))sc+=25;
    if(/female|woman/i.test(n))sc+=8;
    if(/compact|espeak|novelty|bad news|bells|zarvox|trinoids|whisper|albert|fred|junior|ralph/i.test(n))sc-=100;
    if(x.localService===false)sc+=5;return sc}
  function pick(){var vs=window.speechSynthesis?speechSynthesis.getVoices():[];if(!vs.length)return;
    var pool=TI?vs.filter(function(x){return x.lang.slice(0,2)===LG}):vs.filter(function(x){return /^en[-_](US|GB|AU)/i.test(x.lang)});
    pool.sort(function(a,b){return score(b)-score(a)});voice=pool[0]||null;}
  if(window.speechSynthesis){pick();speechSynthesis.onvoiceschanged=pick;}
  function clean(t){return t.replace('sales-solution@risingpoint.io','sales dash solution at rising point dot I O').replace('careers@risingpoint.io','careers at rising point dot I O')
    .replace(/RisingPoint/g,'Rising Point').replace(/&/g,' and ').replace(/\s[\u2013\u2014]\s/g,', ').replace(/\(([^)]*)\)/g,', $1,').replace(/\s*\/\s*/g,' or ').replace(/\s+/g,' ').trim()}
  function chunks(txt){var out=[];(txt.match(/[^.!?]+[.!?]*/g)||[txt]).forEach(function(sn){sn=sn.trim();if(!sn)return;
      if(sn.length<=120){out.push(sn);return}
      var cur='';sn.replace(/([,;:])\s+/g,'$1|').split('|').forEach(function(ph){if((cur+' '+ph).length>110&&cur){out.push(cur.trim());cur=ph}else cur+=' '+ph});if(cur.trim())out.push(cur.trim())});return out}
  function speak(t,intro){if(!vox.checked||!window.speechSynthesis)return;speechSynthesis.cancel();
    var parts=chunks(clean((intro?intro+' ':'')+t));var lang=TI?TI.voice:(voice?voice.lang:'en-US');
    parts.forEach(function(p,i){var u=new SpeechSynthesisUtterance(p);if(voice)u.voice=voice;u.lang=lang;
      var q=/\?\s*$/.test(p),end=/[.!]\s*$/.test(p),greet=intro&&i===0;
      /* gentle, human pacing: slightly slower, small pitch and rate variation per phrase, warmer first line, lifted question ends */
      u.rate=greet?0.9:(0.92+((i*7)%5)*0.01);
      u.pitch=greet?1.06:(q?1.08:(end?0.99:1.03))+(((i*3)%4)-1.5)*0.01;
      u.volume=1;speechSynthesis.speak(u)});}
  function ask(q){q=q.trim();if(!q)return;add('u',q);var r=answer(q);setTimeout(function(){add('t',r.a,r.l);speak(r.a,r.about?(TI?TI.welcome:'Welcome to RisingPoint. I am happy to assist.'):'')},350);}
  function open(){panel.hidden=false;fab.setAttribute('aria-expanded','true');if(!log.children.length){var g=TI?TI.greet:"Hi, I'm Tara, RisingPoint's AI assistant. Ask me about our products, industries, free tools or security, or say \"take me to\" any page and I'll link you there.";add('t',g);}inp.focus();}
  fab.addEventListener('click',function(){panel.hidden?open():(panel.hidden=true)});
  document.getElementById('tara-x').addEventListener('click',function(){panel.hidden=true;if(window.speechSynthesis)speechSynthesis.cancel()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!panel.hidden){panel.hidden=true;fab.focus()}});
  form.addEventListener('submit',function(e){e.preventDefault();ask(inp.value);inp.value=''});
  ['What do you build?','Which industries do you serve?','Free calculators','AI Governance Engine','How secure is my data?','Book a live demo'].forEach(function(t,i){if(TI)t=TI.chips[i];var b=document.createElement('button');b.type='button';b.textContent=t;b.addEventListener('click',function(){ask(t)});chips.appendChild(b)});
  var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR){mic.style.display='none'}else{mic.addEventListener('click',function(){var r=new SR();r.lang=TI?TI.voice:'en-US';r.onresult=function(ev){ask(ev.results[0][0].transcript)};r.onerror=function(){};r.start();mic.classList.add('on');r.onend=function(){mic.classList.remove('on')}})}
})();
