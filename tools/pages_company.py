from layout import acc_item, cta_band, crumb, metric_card
from layout import CHECK

METRICS = [
    ('data-count="98.2" data-suffix="%"', "Resolution & Reconciliation Accuracy", ""),
    ('data-prefix="+" data-count="80" data-suffix="%"', "", "Touchless Recovery Acceleration"),
    ('data-count="99.9" data-suffix="%"', "", "Platform Operational Uptime SLA"),
    ('data-prefix="&lt;" data-count="2" data-suffix="s"', "", "Max Round-Trip Voice Latency"),
]


def _metric(label, sub, attrs, delay):
    return f'''<div class="metric-card glass reveal" style="--d:{delay}">
  <div class="metric-value" {attrs}>0</div>
  <div class="metric-label">{label}</div>
  <div class="metric-sub">{sub}</div>
</div>'''


def case_body(p):
    cases = [
        ("CASE 01 · Fintech", "Autonomous Revenue & Debt Recovery Engine",
         "A micro-loan lender deployed our dual-LLM voice engine (GPT-4o & Claude 3.5 Sonnet) across collections operations.",
         ["90–94% intent accuracy", "+80% touchless recovery", "+40% PTP efficiency", "100% TCPA compliance"]),
        ("CASE 02 · Enterprise Web", "Global Multinational Web Estates",
         "An enterprise AI assistant integrated into cloud-native CMS frameworks for high-scale website crawl optimization and automated schema validation.",
         ["Compounding crawler efficiency", "CRO baselines", "Domain authority growth"]),
        ("CASE 03 · Payments", "Cross-Border Settlement Concierge",
         "A dynamic payment switch handling multi-currency routing across APAC and EMEA corridors.",
         ["−28% intl checkout dropouts", "Zero manual intervention"]),
        ("CASE 04 · Supply Chain", "Procurement Ledger Validation",
         "Automated ledger validation parsing unstructured document streams against live ERP nodes.",
         ["98.2% reconciliation accuracy", "−75% vendor dispute time"]),
    ]
    cards = "".join(
        f'''<article class="case-card glass reveal">
<span class="idx">{tag}</span>
<h3>{title}</h3>
<p>{desc}</p>
<div class="case-results">{''.join(f"<span>{r}</span>" for r in res)}</div>
</article>'''
        for tag, title, desc, res in cases
    )

    quotes = [
        ("RisingPoint's expertise has been a game-changer for our operations. Their AI solutions have empowered us to achieve unprecedented efficiency and innovation.",
         "Sharan Valiram", "Executive Director, Valiram Group (Tumi, Coach, Godiva)"),
        ("They handled our data input needs with impressive speed and accuracy, consistently delivering AI reliable results. Their 24/7 support team went above and beyond.",
         "Hugh Koh", "Chief Vision Officer, PMC"),
        ("The impact of RisingPoint's solutions is profound. They've transformed the way we engage with our customers and operate our business.",
         "Matthew Barsing", "Vice Chairman, Australia Business Council"),
    ]
    quote_cards = "".join(
        f'''<figure class="quote-card glass reveal"><blockquote>{q}</blockquote><cite><b>— {name}</b><span>{role}</span></cite></figure>'''
        for q, name, role in quotes
    )

    m1 = _metric("Resolution & Reconciliation Accuracy", "Multi-LLM verification loop",
                 'data-count="98.2" data-suffix="%"', "0ms")
    m2 = _metric("Touchless Recovery Acceleration", "AI collections bot deployments",
                 'data-prefix="+" data-count="80" data-suffix="%"', "80ms")
    m3 = _metric("Platform Operational Uptime SLA", "Multi-cloud & sovereign VPC estates",
                 'data-count="99.9" data-suffix="%"', "160ms")
    m4 = _metric("Max Round-Trip Voice Latency", "PSTN / SIP / WebRTC voice stack",
                 'data-prefix="&lt;" data-count="2" data-suffix="s"', "240ms")

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Case Studies")}
    <span class="kicker reveal in-view"><span class="dot"></span>Emerald Node&nbsp;·&nbsp;AI that works in Production.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Enterprise Architecture Implementations in Active Production.</h1>
    <p class="lede">Real-world data platform implementations and measurable ROI tracking. Verified corporate cost reductions, benchmarked before a single line of code ships.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="metrics-grid">{m1}{m2}{m3}{m4}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Verified Implementation Index</span>
    <h2 class="section-title reveal">Selected deployments.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Validated Leadership Endorsements</span>
    <h2 class="section-title reveal">What operators say after go-live.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{quote_cards}</div>
  </div>
</section>
{cta_band(p, "Your benchmark could be next.", "Bring us one manual workflow. We'll return a production deployment with contractually mapped ROI.")}
"""


def team_body(p):
    people = [
        ("RM", "Rajesh Melwani", "Founder & CEO",
         "Veteran technology entrepreneur and MIT-trained innovator specializing in enterprise automation, agent builders, and AI governance. Over two decades negotiating and leading high-impact enterprise contracts for Uber, Equinix, Zara, StubHub, Canon and SC Johnson."),
        ("TM", "Dr. Tanushka Mansukhani", "Insurtech & Healthcare Director",
         "Medical background with two decades in clinical practice and healthcare leadership at the intersection of medicine, management, and AI technology."),
        ("AS", "Aparup Sengupta", "Senior Advisor & Governance",
         "Founder & Chairman of AAJ Global Group; former Executive Chairman & Global CEO of Startek & Minacs — led multi-billion-dollar transformations and 18+ acquisitions."),
        ("MK", "Mohit Kumar", "Senior Advisor & Partnerships",
         "30 years of Asia-Pacific leadership across engineering, construction, and international development."),
    ]
    cards = "".join(
        f'''<article class="person glass reveal"><span class="avatar">{ini}</span><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></article>'''
        for ini, n, r, b in people
    )
    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Team")}
    <span class="kicker reveal in-view"><span class="dot"></span>Emerald Node&nbsp;·&nbsp;AI that works in Production.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">The architects behind national-scale systems.</h1>
    <p class="lede">Systems architects who have engineered national digital switches and industrial data platforms — now building production AI for the enterprise.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">Executive Leadership &amp; Advisory Board</span>
    <h2 class="section-title reveal">Operators first. Technologists always.</h2>
    <div class="team-grid" style="margin-top:2.4rem">{cards}</div>
  </div>
</section>
{cta_band(p, "Work directly with the builders.", "No account managers between you and your architect. Schedule a technical briefing and meet the team that ships.")}
"""


def careers_body(p):
    phases = [
        ("01", "Automation Audit", "1–2 Weeks", "Map existing workflows, identify initial targets, define expected latency, accuracy, and compliance perimeters."),
        ("02", "Architecture Accord", "1 Week", "Establish system boundaries, data governance mapping, and SLA contracts."),
        ("03", "Tenant Pilot", "3–5 Weeks", "Deploy parallel agentic logic in isolated client VPC or sovereign cloud environments."),
        ("04", "Production & Scale", "Ongoing", "Full go-live backed by 24/7 MLOps monitoring and automated drift detection."),
        ("05", "People-First Delivery Principle", "Always On", "A dedicated AI Architect is assigned at discovery and stays through go-live — clients communicate directly with the core engineering builder."),
    ]
    timeline = "".join(
        f'''<div class="phase reveal"><span class="phase-num">{n}</span>
<div class="phase-body"><span class="dur">{dur}</span><h3>{t}</h3><p>{d}</p></div></div>'''
        for n, t, dur, d in phases
    )

    code_lines = [
        '<span class="ln">1</span><span class="tk-kw">import</span> {{ Orchestrator }} <span class="tk-kw">from</span> <span class="tk-str">"@risingpoint/core"</span>;',
        '<span class="ln">2</span>',
        '<span class="ln">3</span><span class="tk-kw">const</span> <span class="tk-var">agent</span> = <span class="tk-kw">new</span> <span class="tk-fn">Orchestrator</span>({{',
        '<span class="ln">4</span>  models: [<span class="tk-str">"gpt-4o"</span>, <span class="tk-str">"claude-3.5-sonnet"</span>],',
        '<span class="ln">5</span>  policy: {{ retention: <span class="tk-str">"zero"</span>, region: <span class="tk-str">"sovereign"</span> }},',
        '<span class="ln">6</span>}});',
        '<span class="ln">7</span>',
        '<span class="ln">8</span><span class="tk-kw">await</span> agent.<span class="tk-fn">deploy</span>({{',
        '<span class="ln">9</span>  workflow: <span class="tk-str">"procurement-ledger-validation"</span>,',
        '<span class="ln">10</span>  sla: {{ uptime: <span class="tk-var">99.9</span>, latencyMs: <span class="tk-var">2000</span> }},',
        '<span class="ln">11</span>}}); <span class="tk-cm">// multi-LLM verification on every write-back</span>',
    ]
    code_html = "<br>".join(code_lines)

    tracks = [
        ("systems-architecture.spec.ts", True),
        ("backend-distributed.py", False),
        ("fullstack-interface.tsx", False),
        ("voice-agent-runtime.ts", False),
        ("lakehouse-pipelines.sql", False),
    ]
    side = "".join(
        f'<a href="#track" class="on">{t}</a>' if on else f'<a href="#track">{t}</a>'
        for t, on in tracks
    )

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Careers")}
    <span class="kicker reveal in-view"><span class="dot"></span>Emerald Node&nbsp;·&nbsp;AI that works in Production.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Ship AI that survives production.</h1>
    <p class="lede">Join RisingPoint.io or explore our predictable 5-phase delivery process assigning dedicated AI architects from discovery to go-live.</p>
    <div class="btn-row"><a class="btn btn-primary" href="mailto:careers@risingpoint.io?subject=Engineering%20Application">Apply — Engineering Tracks</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">The 5-Phase Delivery &amp; Engagement Model</span>
    <h2 class="section-title reveal">Predictable from audit to go-live.</h2>
    <div class="phase-list" style="margin-top:2.6rem">{timeline}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Active Engineering Tracks</span>
    <h2 class="section-title reveal">Build the runtime other teams trust.</h2>
    <div class="ide reveal" style="margin-top:2.4rem">
      <div class="ide-side">
        <p>Active Tracks</p>
        {side}
      </div>
      <div class="ide-main">
        <pre class="ide-code">{code_html}</pre>
        <div class="ide-term"><span id="ide-term-line"><span style="color:#00E699;font-weight:600">➜</span> BUILD: SUCCESSFUL (100% TESTS PASSED — 99.9% SLA VERIFIED)</span><span class="caret"></span></div>
      </div>
    </div>
  </div>
</section>
{cta_band(p, "Architects wanted.", "Distributed Python/Java backend engineers, TypeScript/React interface engineers and systems architecture specialists — talk to us.")}
"""


FAQ_DEPLOY = [
    ("How does RisingPoint achieve live environments in days — or under 2 weeks — without breaking our existing infrastructure?",
     "We build non-disruptive middleware and API integration layers on top of your legacy systems. By connecting directly to your existing SAP, Salesforce, Oracle, or custom databases via secure connectors, we run parallel automated workflows that go live without requiring a multi-year rip-and-replace project."),
    ("Can RisingPoint models and workflows be deployed on-premises or in private cloud environments?",
     "Yes. We support full hybrid, multi-cloud (AWS, Azure, GCP), and sovereign on-premises private cloud deployments. For highly regulated clients, all data processing, vector stores, and model inferences remain strictly within your localized network perimeter."),
    ("Is RisingPoint an implementation agency or a software platform?",
     "We are an enterprise software platform and AI infrastructure provider. We deliver production-hardened software logic and agentic ecosystems rather than lightweight experimental sandboxes or unstable wrappers."),
]

FAQ_SECURITY = [
    ("How do you handle data privacy and prevent LLMs from training on our proprietary data?",
     "Zero enterprise data is ever used to train public models. We deploy zero-retention API endpoints and private, dedicated model instances where your data is encrypted at rest (AES-256) and in transit (TLS 1.3). Your proprietary data, knowledge bases, and logs remain 100% your intellectual property."),
    ("How does your AI Governance engine ensure audit readiness for regulatory bodies?",
     "Every action taken by our autonomous agents writes a human-readable, immutable justification log stored in a tamper-evident ledger detailing the exact input variables, model version, and business reasoning used, ensuring full compliance with frameworks like GDPR, PDPA, NDMO, SAMA, and QCMA."),
    ("How does RisingPoint insulate clients from public model API changes?",
     "Our proprietary Multi-LLM Orchestration Layer decouples your enterprise business logic from public API variance, absorbing new flagship models automatically without breaking compliance or requiring code rewrites."),
]

FAQ_COMMERCIAL = [
    ("How are ROI benchmarks set and verified before implementation?",
     "During our initial technical scoping phase, we define clear quantitative Key Performance Indicators (KPIs)—such as reducing manual processing hours, decreasing error rates, or lowering fleet logistics expenses. Contractual milestones are mapped directly to these verified operational metrics."),
    ("What level of ongoing support and maintenance is provided post-launch?",
     "We provide continuous 24/7 MLOps monitoring, automated model drift detection, schema updates, and dedicated L3 engineering support. Our team actively monitors system latency, token usage, and pipeline health to guarantee our 99.9% uptime SLA."),
]


def faq_body(p):
    items = []
    for q, a in FAQ_DEPLOY:
        items.append(f'<div class="faq-item" data-cat="deployment">{acc_item(q, a, cat="Deployment & Stack")}</div>')
    for q, a in FAQ_SECURITY:
        items.append(f'<div class="faq-item" data-cat="security">{acc_item(q, a, cat="Security & Governance")}</div>')
    for q, a in FAQ_COMMERCIAL:
        items.append(f'<div class="faq-item" data-cat="commercials">{acc_item(q, a, cat="Commercials & Operations")}</div>')

    return f"""
<section class="page-hero">
  <div class="container center" style="text-align:center;max-width:56rem;margin-inline:auto">
    <span class="kicker reveal in-view"><span class="dot"></span>Emerald Node&nbsp;·&nbsp;AI that works in Production.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Enterprise FAQ &amp; Technical Knowledge Base.</h1>
    <p class="lede">Full technical, compliance, security, and operational answers — on-premises deployments, data privacy, and MLOps support.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="filter-bar">
      <button class="filter-btn active" data-filter="all">View All</button>
      <button class="filter-btn" data-filter="deployment">Deployment &amp; Stack</button>
      <button class="filter-btn" data-filter="security">Security &amp; Governance</button>
      <button class="filter-btn" data-filter="commercials">Commercials &amp; Operations</button>
    </div>
    <div class="stack" style="gap:.9rem">{''.join(items)}</div>
  </div>
</section>
{cta_band(p, "Still have questions?", "Ask an engineer directly — not a sales script. Book a technical briefing.")}
"""
