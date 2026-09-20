from layout import cta_band, crumb, metric_card
from layout import BOLT, BRAIN, CHAT, MIC, DB, LOCK, ROUTE, CHECK


def _head(section, current, kicker, title_html, lede):
    return f"""
<section class="page-hero">
  <div class="container">
    {crumb(section, current)}
    <span class="kicker reveal in-view"><span class="dot"></span>{kicker}</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.3rem,4.4vw,3.6rem)">{title_html}</h1>
    <p class="lede">{lede}</p>
    <div class="btn-row"><a class="btn btn-primary" href="mailto:sales-solution@risingpoint.io?subject=Schedule%20AI%20Audit">Request an Enterprise AI Audit</a></div>
  </div>
</section>
"""


CTA_BTN = '<div class="btn-row"><a class="btn btn-primary" href="mailto:sales-solution@risingpoint.io?subject=Schedule%20AI%20Audit">Request an Enterprise AI Audit</a></div>'


def energy_body(p):
    use_cases = [
        (MIC, "HSE Incident Reporting & Response", "Multilingual voice-processing applications for field technicians to log, categorize, and escalate pipeline/installation incidents."),
        (BRAIN, "Upstream Asset Performance Analytics", "Unifies real-time sensor streams and equipment metrics for predictive maintenance."),
        (LOCK, "Contractor & Vendor Access Infrastructure", "Voice and text validation portals handling automated entry permit verification and regulatory checks."),
        (DB, "Regulatory & Asset Document Mining", "Data ingestion engines processing Production Sharing Contracts (PSCs) and environmental dossiers."),
        (ROUTE, "Fuel & Product Intake Logistics Platform", "Real-time interface tracking volume flows, carrier schedules, and custom pipeline allocations."),
    ]
    uc = "".join(
        f'<article class="cap-card glass reveal"><span class="icn">{ic}</span><h3>{t}</h3><p>{d}</p></article>'
        for ic, t, d in use_cases
    )
    return _head(
        "Industries", "Energy &amp; Utilities",
        "RisingPoint.io · AI-Native Enterprise Engineering.",
        "Production AI for global energy networks.",
        "From upstream asset analytics to multilingual HSE voice incident reporting and fuel intake logistics — engineered for the field conditions and regulators of global energy operations.",
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Sector Implementations</span>
    <h2 class="section-title reveal">Built for the wellhead, the pipeline and the regulator.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{uc}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="window reveal">
      <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">UPSTREAM OPERATIONS DASHBOARD — LIVE</span></div>
      <div style="padding:1.4rem">
        <div class="gauges">
          <div class="gauge" style="--v:76"><b>76 psi</b><small>Pipeline Pressure · Line-4</small></div>
          <div class="gauge" style="--v:88"><b>88 m³/h</b><small>Volumetric Flow · Intake-A</small></div>
          <div class="gauge" style="--v:64"><b>64%</b><small>Tank Level · Farm-2</small></div>
        </div>
        <div class="table-wrap" style="background:transparent;border:none;backdrop-filter:none">
          <table class="data-table" style="min-width:560px">
            <thead><tr><th>Carrier</th><th>Intake Slot</th><th>Volume</th><th>Status</th></tr></thead>
            <tbody>
              <tr><td>TRK-2091 · Al-Noor Logistics</td><td>Gate B · 14:00–15:00</td><td>38,400 L</td><td style="color:var(--emerald)">Auto-cleared ✓</td></tr>
              <tr><td>TRK-1148 · Gulf Freight Co.</td><td>Gate A · 15:30–16:30</td><td>29,150 L</td><td style="color:#FFD166">Permit verifying…</td></tr>
              <tr><td>TRK-3370 · Petromax Haulage</td><td>Gate C · 16:00–17:00</td><td>41,900 L</td><td style="color:var(--emerald)">Slot confirmed ✓</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</section>
{cta_band(p, "Operational AI that survives field conditions.", "Multilingual voice intake, predictive maintenance and logistics automation — hardened for energy networks.")}
"""


def auto_body(p):
    rows = [
        ("Fragmented Regional Logistics Tracking", "Dynamic unified operations monitoring panels with exception alerts.", "Real-time cross-border tracking."),
        ("Extended Order-To-Delivery Cycles", "Predictive demand forecasting models combined with automated workflow routing.", "Accelerated order throughput."),
        ("Siloed Legacy Systems", "Non-disruptive integration layers bridging mainframes with modern analytics.", "Zero system downtime migration."),
        ("Inconsistent Dealership Network Performance", "Automated dealer workflow engines linked to real-time metric tracking.", "Standardized network SLAs."),
        ("Extended Aftersales & Warranty Backlogs", "Automated document ingestion matching warranty claims against spare parts tracking.", "Fast-tracked warranty settlement."),
    ]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td style='color:var(--emerald)'>{c}</td></tr>" for a, b, c in rows)

    tree = """
<svg viewBox="0 0 640 240" aria-label="Cross-border component shipping tree">
  <g fill="none" stroke="rgba(255,255,255,.22)" stroke-width="1.4" class="ship-lines">
    <path d="M60 120 H180"/>
    <path d="M180 120 C230 120 230 56 280 56"/>
    <path d="M180 120 C230 120 230 120 280 120"/>
    <path d="M180 120 C230 120 230 184 280 184"/>
    <path d="M380 56 C430 56 430 34 480 34"/>
    <path d="M380 56 C430 56 430 78 480 78"/>
    <path d="M380 120 C430 120 430 98 480 98"/>
    <path d="M380 120 C430 120 430 142 480 142"/>
    <path d="M380 184 C430 184 430 162 480 162"/>
    <path d="M380 184 C430 184 430 206 480 206"/>
  </g>
  <g font-family="var(--mono)" font-size="11">
    <g><circle cx="48" cy="120" r="9" fill="#00E699"/><text x="66" y="124" fill="#fff">OEM Mainframe</text></g>
    <g><circle cx="180" cy="120" r="7" fill="#10B981"/><text x="150" y="146" fill="#6B7684">Integration Layer</text></g>
    <g><circle cx="284" cy="56" r="6" fill="rgba(0,230,153,.75)"/><text x="298" y="60" fill="#C9D3DE">EMEA Hub</text></g>
    <g><circle cx="284" cy="120" r="6" fill="rgba(0,230,153,.75)"/><text x="298" y="124" fill="#C9D3DE">APAC Hub</text></g>
    <g><circle cx="284" cy="184" r="6" fill="rgba(0,230,153,.75)"/><text x="298" y="188" fill="#C9D3DE">AMER Hub</text></g>
    <g class="leaf"><circle cx="484" cy="34" r="5"/><text x="498" y="38" fill="#9AA7B4">Dealer 214</text></g>
    <g class="leaf"><circle cx="484" cy="78" r="5"/><text x="498" y="82" fill="#9AA7B4">Port · Rotterdam</text></g>
    <g class="leaf"><circle cx="484" cy="98" r="5"/><text x="498" y="102" fill="#9AA7B4">Dealer 87</text></g>
    <g class="leaf"><circle cx="484" cy="142" r="5"/><text x="498" y="146" fill="#9AA7B4">Plant · Chakan</text></g>
    <g class="leaf"><circle cx="484" cy="162" r="5"/><text x="498" y="166" fill="#9AA7B4">Dealer 341</text></g>
    <g class="leaf"><circle cx="484" cy="206" r="5"/><text x="498" y="210" fill="#9AA7B4">DC · Texas</text></g>
  </g>
</svg>"""

    return _head(
        "Industries", "Automotive &amp; OEM",
        "RisingPoint.io · AI-Native Enterprise Engineering.",
        "Enterprise AI platforms for automotive OEMs.",
        "Modernize OEM operations and dealer networks with non-disruptive AI layers that bridge mainframes with dynamic demand analytics.",
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Challenge → Solution → Impact</span>
    <h2 class="section-title reveal">The OEM operational matrix.</h2>
    <div class="table-wrap reveal" style="margin-top:2rem">
      <table class="data-table">
        <thead><tr><th>OEM Operational Challenge</th><th>RisingPoint Production AI Solution</th><th>Operational Impact Benchmark</th></tr></thead>
        <tbody>{tr}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="two-col">
      <div class="reveal">
        <span class="eyebrow">Live Integration Pathways</span>
        <h2 class="section-sub">One mainframe. Every dealer. Zero downtime.</h2>
        <p class="lede">Hover any node to trace its pathway. RisingPoint's integration layer lights up cross-border component shipping trees from a single source system — no rip-and-replace migration required.</p>
        <div class="stat-line">
          <span class="stat-pill">Zero-downtime mainframe bridging</span>
          <span class="stat-pill v">Real-time exception alerts</span>
        </div>
      </div>
      <div class="window ship-tree reveal" style="--d:120ms;padding:1.4rem">
        <div class="win-chrome" style="margin:-1.4rem -1.4rem 1.2rem"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">CROSS-BORDER SHIPPING TREE — HOVER TO TRACE</span></div>
        {tree}
      </div>
    </div>
  </div>
</section>
{cta_band(p, "Your mainframe just learned new tricks.", "Bridge legacy OEM systems with production AI — without stopping the line.")}
"""


def fmcg_body(p):
    workers = [
        ("Auto-Replenishment Specialist", "Monitors global inventory variations to route purchase orders automatically."),
        ("Dynamic Distribution Routing System", "Re-computes logistics paths daily to lower fleet expenses by up to 18%."),
        ("Automated Invoice Verification Agent", "3-way cross-referencing across invoices, original orders, and warehouse receipts."),
        ("Deep Anomaly Protection Framework", "Flags double-entries or pricing inconsistencies before accounting posting."),
        ("Cold Chain Compliance Sentinel", "Monitors environmental thresholds 24/7 with verifiable audit trails."),
    ]
    w = "".join(
        f'''<div class="feature-item reveal"><span class="fi-ic">{CHECK}</span><div><h3>{t}</h3><p>{d}</p></div></div>'''
        for t, d in workers
    )

    triggers = [
        '<span class="chip-block trigger"><span class="dotc"></span>Expiry Alert &lt; 45 days</span>',
        '<span class="chip-block trigger"><span class="dotc"></span>Stockout Risk &gt; 70%</span>',
        '<span class="chip-block trigger"><span class="dotc"></span>Price Variance Detected</span>',
    ]
    actions = [
        '<span class="chip-block action"><span class="dotc"></span>Dynamic Discount Route</span>',
        '<span class="chip-block action"><span class="dotc"></span>Emergency PO · Alt Supplier</span>',
        '<span class="chip-block action"><span class="dotc"></span>Hold Posting → Anomaly Review</span>',
    ]

    return _head(
        "Industries", "FMCG, Retail &amp; Distribution",
        "RisingPoint.io · AI-Native Enterprise Engineering.",
        "Five managed digital workers. One distribution engine.",
        "Eliminate overstock liabilities and automate distribution. RisingPoint deploys five managed digital workers across FMCG inventory, routing, and invoicing.",
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Managed Digital Workers</span>
    <h2 class="section-title reveal">Your distribution back office, staffed by agents.</h2>
    <div class="feature-list" style="margin-top:2.4rem;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));display:grid">{w}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="window reveal">
      <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">FMCG AGENT BUILDER — NO-CODE WORKFLOW GRID</span></div>
      <div style="padding:1.5rem">
        <p style="color:var(--muted);font-size:.85rem;margin-bottom:1.1rem">Drag-and-drop workspace simulating custom workflow triggers:</p>
        <div class="builder-grid">
          <div class="builder-col">
            <span class="panel-label">When this happens…</span>
            {''.join(triggers)}
          </div>
          <div class="builder-mid">→</div>
          <div class="builder-col">
            <span class="panel-label">…the platform executes</span>
            {''.join(actions)}
          </div>
        </div>
        <ul class="agent-log" style="margin-top:1.4rem">
          <li><span class="t">06:00:02</span>nightly recompute — 1,204 routes optimized · fleet cost −17.6%</li>
          <li><span class="t">06:00:09</span>expiry sweep → 312 SKUs flagged · discount routes armed</li>
          <li><span class="t">06:00:11</span>cold chain sentinel · 0 threshold breaches last 24h</li>
        </ul>
      </div>
    </div>
  </div>
</section>
{cta_band(p, "Overstock out. Throughput in.", "Deploy five managed digital workers across inventory, routing and invoicing — measured against your own benchmarks.")}
"""


def fintech_body(p):
    blips = [
        ('style="left:22%;top:30%"', ""), ('style="left:58%;top:18%"', ""),
        ('style="left:70%;top:55%"', 'style="animation-delay:1.2s"'),
        ('style="left:35%;top:62%"', 'style="animation-delay:.7s"'),
        ('style="left:47%;top:40%"', 'style="animation-delay:1.8s"'),
    ]
    blips_html = "".join(f'<span class="blip" {attrs}></span>' for attrs, delay in blips)
    red = '<span class="blip red" style="left:63%;top:26%;animation-delay:.4s"></span>'
    callout = '<span class="fraud-callout" style="right:8%;top:14%">&#9888; FRAUD ISOLATED &middot; 212ms</span>'

    pillars = [
        (CHAT, "", "AI Digital Assistant (LLM/NLP)",
         "Production-grade conversational AI embedded directly into mobile banking interfaces. Handles natural language financial queries, transaction execution, spending analysis, and contextual help across 60+ languages.",
         '<span class="stat-pill">60+ languages</span><span class="stat-pill v">&lt;2s round-trip</span>'),
        (BOLT, "violet", "Fraud &amp; Risk AI",
         "Real-time machine learning models for behavioral anomaly detection, geo-location fraud flags, and multi-dimensional risk scoring operating at sub-second inference speed.",
         '<span class="stat-pill">Sub-second inference</span>'),
        (LOCK, "blue", "Dynamic Modular KYC / KYB Onboarding",
         "Branchless, paperless registration with biometric liveness detection, dynamic identity verification, and tiered transaction limits.",
         '<span class="stat-pill b">Biometric liveness</span>'),
        (BRAIN, "", "Personalised Financial Insights &amp; Wellness",
         "Natural language spending categorization, daily and weekly summaries, budget forecasting, and AI financial coaching.",
         ''),
    ]
    pillar_cards = "".join(
        f'<article class="cap-card glass reveal" style="--d:{i*90}ms"><span class="icn {cls}">{ic}</span>'
        f'<h3>{t}</h3><p>{d}</p>' + (f'<div class="stat-line">{pills}</div>' if pills else '') + '</article>'
        for i, (ic, cls, t, d, pills) in enumerate(pillars)
    )

    collections = [
        ("Behavioral Decisioning &amp; DPD Segmentation", "Real-time scoring based on Days Past Due (DPD), past payment behavior, and customer risk profiles."),
        ("Multi-Channel Automated Outreach", "Coordinated voice, SMS, WhatsApp, and email agent communication tuned for optimal engagement times."),
        ("Promise-to-Pay (PTP) Tracking", "Real-time logging of customer payment commitments with automated reminder triggering and settlement links."),
        ("Integrated Payment Triggering", "Direct link to payment gateways allowing instant balance resolution during chat or call sessions."),
    ]
    coll_html = "".join(
        f'<div class="feature-item"><span class="fi-ic">{CHECK}</span><div><h3>{t}</h3><p>{d}</p></div></div>'
        for t, d in collections
    )

    payments = [
        ("DuitNow QR &amp; PayNet RPP Certification", "ISO 8583 and API handling, static and dynamic QR generation, real-time merchant notification, and PayNet standard certification."),
        ("Settlement Engine", "Multi-scheme aggregation, merchant hierarchy management, split settlement routing, dynamic fee deduction, and automated reconciliation payout instructions."),
        ("Virtual Cards &amp; Multi-Currency Accounts", "Instant virtual card issuance, multi-currency wallets, and biometric authorization modules."),
    ]
    pay_html = "".join(
        f'<div class="feature-item"><span class="fi-ic">{CHECK}</span><div><h3>{t}</h3><p>{d}</p></div></div>'
        for t, d in payments
    )

    insurance = [
        ("Dynamic Intake &amp; Lead Qualification Agent", "Conversational voice and chat agents qualify inbound leads, collect risk profiles, and pre-fill policy documentation."),
        ("Multi-Carrier &amp; Multi-Product Quote Engine", "Calculates risk-adjusted premiums, applies regional tariffs, and presents tailored coverage tiers in real time."),
        ("Automated Underwriting &amp; Verification Workflow", "Cross-references customer inputs with registry databases, medical coding rules, and financial records to accelerate policy approval."),
        ("Omnichannel Distribution &amp; Renewal Engine", "Automates policy issuance, payment collection, mid-term adjustments, and automated renewal reminders across SMS, WhatsApp, and email."),
    ]
    ins_html = "".join(
        f'<div class="feature-item"><span class="fi-ic">{CHECK}</span><div><h3>{t}</h3><p>{d}</p></div></div>'
        for t, d in insurance
    )

    cdp = [
        ("Unified CDP &amp; Campaign Intelligence", "Predictive segmentation for high-frequency, dormant, and churn-risk accounts with channel-optimized messaging push."),
        ("Enterprise MLOps Infrastructure", "Cloud-native model lifecycle management, drift detection, explainable AI scoring, and fairness monitoring across models."),
    ]
    cdp_html = "".join(
        f'<article class="cap-card glass reveal"><span class="icn blue">{DB}</span><h3>{t}</h3><p>{d}</p></article>'
        for t, d in cdp
    )

    return _head(
        "Industries", "Fintech, Banking &amp; Insurance",
        "RisingPoint.io · AI-Native Enterprise Engineering.",
        "AI-First Digital Banking &amp;<br>Financial Platform Architecture.",
        "End-to-end architecture, development, integration, and long-term support &mdash; from blueprint to production go-live across the EU, GCC, APAC, and North America. Neo-banking engines, AI collections, real-time fraud scoring, DuitNow QR settlement, and full insurance distribution workflows.",
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Full-Stack Digital Banking &amp; Neo-Banking Architecture</span>
    <h2 class="section-title reveal">Four pillars of the banking platform.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{pillar_cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">AI Collections &amp; Automated Debt Recovery Engine</span>
    <h2 class="section-title reveal">Intelligent debt recovery, behavioral decisioning &amp; automated outreach.</h2>
    <p class="lede reveal">Move from manual phone calls to self-correcting collections workflows that scale without increasing headcount.</p>
    <div class="split-2" style="margin-top:2.4rem;align-items:start">
      <div class="panel glass reveal">
        <span class="panel-label">Key Capabilities</span>
        <div class="feature-list">{coll_html}</div>
      </div>
      <div class="panel glass good reveal" style="--d:120ms">
        <span class="panel-label">Quantified Operational Impact</span>
        <div class="metrics-grid" style="grid-template-columns:1fr;gap:1rem">
          {metric_card("40&ndash;50%", "Increase in Loan Recovery Rates", "Behavioral decisioning across DPD bands")}
          {metric_card("", "Reduction in Manual Collection Labour Costs", "Automated multi-channel outreach", 'data-count="40" data-suffix="%"', "80ms")}
          {metric_card("3x", "Higher Customer Engagement &amp; PTP Capture", "Optimal-time outreach &amp; settlement links", "", "160ms")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Payment Infrastructure &amp; Settlement Engine</span>
    <h2 class="section-title reveal">DuitNow QR / PayNet RPP gateway &amp; multi-scheme settlement.</h2>
    <div class="two-col" style="margin-top:2.4rem">
      <div class="panel glass reveal">
        <span class="panel-label">Capabilities Breakdown</span>
        <div class="feature-list">{pay_html}</div>
      </div>
      <div class="window reveal" style="--d:120ms">
        <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">TRANSACTION RADAR &mdash; LEDGER STREAM</span></div>
        <div style="padding:1.2rem"><div class="radar"><span class="sweep"></span>{blips_html}{red}{callout}</div></div>
        <ul class="agent-log" style="padding:0 1.2rem 1.2rem">
          <li><span class="t">18:22:04</span>txn stream &middot; 41,208 TPS nominal</li>
          <li><span class="t">18:22:05</span>velocity anomaly &middot; card &bull;4417 &rarr; <span class="warn">quarantined in 212ms</span></li>
          <li><span class="t">18:22:05</span>dual-model consensus &middot; fraud probability 0.97 &middot; <span class="ok">settlement blocked</span></li>
          <li><span class="t">18:22:06</span>case auto-filed &middot; evidence bundle hashed</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Insurance Sales, Distribution &amp; Policy Workflows</span>
    <h2 class="section-title reveal">End-to-end agentic automation for insurance sales &amp; distribution.</h2>
    <p class="lede reveal">Orchestrating complex policy origination, cross-selling, and underwriting validation &mdash; from first enquiry to renewal.</p>
    <div class="panel glass reveal" style="margin-top:2.4rem;border-color:rgba(0,230,153,.28)">
      <span class="panel-label">Core Modules</span>
      <div class="feature-list">{ins_html}</div>
    </div>
    <div class="stat-line" style="margin-top:1.6rem">
      <span class="stat-pill">Issuance 5 days &rarr; 3 minutes</span>
      <span class="stat-pill b">100% regulatory audit score</span>
      <span class="stat-pill v">+34% agent network productivity</span>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Customer Engagement &amp; MLOps Infrastructure</span>
    <h2 class="section-title reveal">Unified CDP, campaign intelligence &amp; MLOps.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{cdp_html}</div>
  </div>
</section>
{cta_band(p, "Banking infrastructure that moves at market speed.", "Neo-banking engines, AI collections, PayNet-certified settlement and insurance distribution &mdash; engineered on a compliance-first runtime.")}
"""


def travel_body(p):
    prices = [
        ("Flight DXB → SIN · Economy", 488),
        ("Harbour Suite · Nightly Rate", 210),
        ("Premium Travel Duffel · 40L", 185),
        ("Airport Lounge Pass", 46),
    ]
    cards = "".join(
        f'''<div class="price-card glass reveal" style="--d:{i*90}ms">
<small>{name}</small>
<span class="price" data-price="{base}">${base}.00</span>
<span class="delta up">▲ live</span>
</div>'''
        for i, (name, base) in enumerate(prices)
    )

    mods_data = [
        (ROUTE, "", "Automated Booking & Rescheduling Worker", "An autonomous multi-channel agent tracking transit adjustments and updating GDS platforms without manual support."),
        (DB, " blue", "Cross-Border Settlement Concierge", "Real-time localized clearing logic and dynamic alternative payment routing — driving a 28% decline in international checkout dropouts."),
        (BOLT, " violet", "Dynamic Pricing & Elasticity Engine", "Real-time price optimization tracking competitor metrics and seasonal demand signals across every SKU and route."),
        (BRAIN, "", "Hyper-Personalized Product Recommender", "Deep learning models tracking browsing behavior and customer profiles to serve real-time purchasing recommendations."),
    ]
    mods = "".join(
        f'<article class="cap-card glass reveal"{st}><span class="icn{cls}">{ic}</span><h3>{t}</h3><p>{d}</p></article>'
        for st, (ic, cls, t, d) in zip(
            ['', ' style="--d:90ms"', ' style="--d:180ms"', ' style="--d:270ms"'],
            mods_data,
        )
    )

    return _head(
        "Industries", "Travel &amp; Retail",
        "RisingPoint.io · AI-Native Enterprise Engineering.",
        "Travel AI engines &amp; omni-channel retail platforms.",
        "High-throughput AI for travel networks and retail brands — dynamic pricing elasticity, automated booking workers, and hyper-personalization running against live demand signals.",
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Core Modules</span>
    <h2 class="section-title reveal">Priced by signal. Booked by agent.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{mods}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="window reveal">
      <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">ELASTICITY ENGINE — LIVE PRICE ADJUSTMENTS</span></div>
      <div style="padding:1.5rem;display:flex;flex-wrap:wrap;gap:1rem">{cards}</div>
      <p style="color:var(--dim);font-size:.72rem;font-family:var(--mono);padding:0 1.5rem 1.3rem">adjusting against competitor inventories + seasonal demand signals every 2.6s</p>
    </div>
    <div class="stat-line" style="justify-content:center;margin-top:1.8rem">
      <span class="stat-pill">−28% international checkout dropouts</span>
      <span class="stat-pill b">GDS-native updates</span>
      <span class="stat-pill v">Omni-channel personalization</span>
    </div>
  </div>
</section>
{cta_band(p, "Every price point, a decision.", "Put elasticity engines and autonomous booking workers between your inventory and your market.")}
"""
