import math

from layout import (acc_item, metric_card, cta_band, CHECK, BOLT, DB, ROUTE,
                    LOCK, CAPS, INDS, CTA_HREF)


def burst_circles(cx, cy, scale=1.0):
    dots = []
    rings = [
        (13, 5, 5.0, 8.0, -math.pi / 7),
        (25, 7, 3.6, 5.4, math.pi / 9),
        (37, 11, 1.8, 3.2, math.pi / 16),
    ]
    out = []
    for r, n, lo, hi, phase in rings:
        for i in range(n):
            a = phase + (2 * math.pi * i / n)
            x = cx + r * scale * math.cos(a)
            y = cy + r * scale * math.sin(a)
            s = (lo + (hi - lo) * ((i % 3) / 2)) * scale
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.1f}"/>')
    return "".join(out)


def chip(cx, cy, name, sub=""):
    s = f'<tspan x="{cx}" dy="0" font-weight="700" font-size="13" fill="#FFFFFF">{name}</tspan>'
    if sub:
        s += f'<tspan x="{cx}" dy="13" font-size="8.5" fill="#6B7684">{sub}</tspan>'
    h = 44 if sub else 34
    return (
        f'<g><rect x="{cx-64}" y="{cy-h/2}" width="128" height="{h}" rx="11" '
        f'fill="rgba(10,16,26,.9)" stroke="rgba(255,255,255,.14)"/>'
        f'<text text-anchor="middle" y="{cy+(-4 if sub else 4)}">{s}</text></g>'
    )


def node_engine():
    p1 = "M380 210 Q300 140 186 92"
    p2 = "M380 210 Q460 140 574 92"
    p3 = "M380 210 Q290 290 184 330"
    p4 = "M380 210 Q470 290 576 330"

    def pulse(path, dur, begin, color="#00E699", r=3.2):
        return (
            f'<circle r="{r}" fill="{color}" opacity=".95">'
            f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/></circle>'
        )

    labels = [
        (296, 158, "Model Router"),
        (468, 158, "Guardrails & Redaction"),
        (288, 272, "State · Memory · Policy"),
        (474, 272, "Tool & Write-Back Exec."),
    ]
    lbl = "".join(
        f'<text x="{x}" y="{y}" font-family="var(--mono)" font-size="9" fill="#5E6B79" letter-spacing="1">{t}</text>'
        for x, y, t in labels
    )
    return f"""
<svg viewBox="0 0 760 420" role="img" aria-label="RisingPoint orchestration core streaming data to enterprise systems">
  <defs>
    <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="rgba(0,230,153,.32)"/>
      <stop offset="70%" stop-color="rgba(0,230,153,.05)"/>
      <stop offset="100%" stop-color="transparent"/>
    </radialGradient>
    <pattern id="grid" width="38" height="38" patternUnits="userSpaceOnUse">
      <path d="M38 0H0V38" fill="none" stroke="rgba(255,255,255,.045)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="760" height="420" fill="url(#grid)"/>
  <circle cx="380" cy="210" r="120" fill="url(#coreGlow)"/>
  <path class="flow-path slow grayed" d="M120 84 Q240 130 366 200"/>
  <path class="flow-path slow grayed" d="M640 84 Q520 130 394 200"/>
  <path class="flow-path slow grayed" d="M118 338 Q250 280 372 224"/>
  <path class="flow-path slow grayed" d="M642 338 Q510 280 388 224"/>
  <path class="flow-path" d="{p1}"/>
  <path class="flow-path slow" d="{p2}"/>
  <path class="flow-path" d="{p3}"/>
  <path class="flow-path slow" d="{p4}"/>
  {pulse(p1, 3.0, 0)}
  {pulse(p2, 3.6, 1.1)}
  {pulse(p3, 3.3, .55)}
  {pulse(p4, 3.9, 1.7)}
  {pulse(p1, 4.4, 2.1, "#8B5CF6", 2.4)}
  {pulse(p4, 4.8, .8, "#2563EB", 2.4)}
  <g fill="#00E699">{burst_circles(380, 210, 1.02)}</g>
  <text x="380" y="266" text-anchor="middle" font-family="var(--mono)" font-size="10" fill="#9AA7B4" letter-spacing="2">RISINGPOINT ORCHESTRATION CORE</text>
  {chip(115, 86, "SAP")}
  {chip(645, 86, "Salesforce")}
  {chip(112, 340, "Oracle")}
  {chip(648, 340, "Snowflake")}
  {lbl}
</svg>"""


FAQ_HOME = [
    ("How does RisingPoint&rsquo;s Enterprise Agent Builder differ from standard LLM wrappers?",
     "Standard wrappers simply forward prompts to public APIs. RisingPoint&rsquo;s Enterprise Agent Builder provides a full production studio with visual drag-and-drop workflow canvases, Python/TypeScript code nodes, role-based guardrails, dynamic memory state management, and 45 pre-built Model Context Protocol (MCP) tool bindings. It enables agents to execute complex, multi-step actions inside enterprise software (SAP, Salesforce, Oracle, Core Banking) with total deterministic control."),
    ("Why is RisingPoint replacing traditional BI tools like Power BI with Conversational Agentic AI?",
     "Traditional BI tools require static dashboard maintenance, rigid data models, and manual report building. RisingPoint&rsquo;s Conversational Agentic AI allows executives, operational staff, and clients to query backend data systems using plain natural language. Agents dynamically write schema-validated SQL queries, perform calculations, synthesize trend insights, and present visual summaries instantly &mdash; turning passive reports into active execution workflows."),
    ("How does RisingPoint enforce AI Governance and regulatory compliance?",
     "RisingPoint integrates an Enterprise AI Governance Engine directly into its core proxy layer. It continuously monitors model performance for drift, output toxicity, and hallucination rates. It automatically redacts PII and sensitive internal data within sub-5ms latency before prompts reach any LLM. Every decision, tool execution, and prompt log is cryptographically recorded in immutable audit stores for regulatory inspection across GDPR, PDPA, PCI DSS, and local banking guidelines."),
]


CHECK_ITEM = lambda t: f'<span>{CHECK}{t}</span>'


def body(p):
    icons = [BOLT, DB, ROUTE, LOCK]
    icls = ["", "blue", "violet", ""]
    modules = [
        ("capabilities/intelligent-automation", "Enterprise Agent Builder Studio",
         "Drag-and-drop visual workflow canvas combined with code-native Python/TypeScript development. Build, simulate, and deploy multi-turn autonomous agent networks with custom tool bindings and dynamic memory state."),
        ("industries/fintech-insurance", "Full-Stack Fintech &amp; Payment Platform",
         "Modular digital banking engines, AI-powered collections, real-time fraud scoring, DuitNow QR / PayNet RPP ISO 8583 gateways, and dynamic KYC/KYB onboarding."),
        ("capabilities/bi-analytics", "Conversational Agentic AI &amp; AI Governance",
         "Interactive chat intelligence that replaces legacy BI dashboards with natural language data querying, supported by real-time model drift detection, PII redaction, and compliance auditing."),
        ("industries/fintech-insurance", "Insurance Sales &amp; Distribution Workflows",
         "Autonomous end-to-end agentic pipelines handling lead intake, dynamic quote generation, policy underwriting validation, and multi-channel fulfillment."),
    ]
    caps_cards = ""
    for i, (slug, name, desc) in enumerate(modules):
        caps_cards += f'<a class="cap-card glass reveal" href="{p}{slug}.html">' \
            f'<span class="icn {icls[i]}">{icons[i]}</span><h3>{name}</h3><p>{desc}</p>' \
            f'<span class="card-link">Explore module</span></a>'

    ind_tags = ["Financial Services", "Automotive &amp; OEM", "FMCG &amp; Distribution", "Travel &amp; Retail"]
    ind_subs = [
        "Neo-banking engines, AI collections, sub-second fraud scoring and insurance distribution workflows.",
        "Upstream asset analytics, multilingual HSE voice reporting and fuel intake logistics.",
        "Non-disruptive AI layers bridging mainframes with dynamic demand analytics.",
        "Five managed digital workers across inventory, routing and invoicing.",
        "Dynamic pricing elasticity, automated booking workers and hyper-personalization.",
    ]
    inds_cards = "".join(
        f'<a class="industry-card glass reveal" href="{p}industries/{slug}.html">'
        f'<span class="tag">{tag}</span><h3>{name}</h3><p>{ind_subs[i]}</p></a>'
        for i, ((slug, name, _), tag) in enumerate(zip(INDS, ind_tags))
    )

    logos = ["Liberty Insurance", "xtralife", "COACH", "PMC", "Kurnia Insurans", "Boost",
             "Edgepoint Infrastructure", "Axiata", "Valiram Group (Tumi &amp; Coach)",
             "Australia Business Council (ABC)"]
    logo_grid = "".join(f'<span class="logo-cell">{l}</span>' for l in logos)

    mq = ["SAP", "Salesforce", "Oracle", "Azure", "Snowflake", "AWS", "Core Banking", "PayNet RPP", "Microsoft Dynamics 365", "Databricks"]
    marquee = '<div class="marquee-track">' + "".join(f'<span class="mq-chip">{m}</span>' for m in mq) + "</div>"

    quotes = [
        ("Luxury Retail &amp; Omnichannel",
         "Rising Point&rsquo;s expertise has been a game-changer for our operations. Their AI Agents have empowered us to achieve unprecedented efficiency and innovation. They represent a trusted partnership &mdash; going beyond conventional vendor expectations.",
         "Sharan Valiram", "Executive Director, Valiram Group (Tumi &amp; Victoria&rsquo;s Secret)"),
        ("Brand Execution &amp; AI Operations",
         "They handled our data input needs for custom AI Agents with impressive speed and accuracy, consistently delivering reliable results. We needed 24/7 support throughout our campaign, and their team went above and beyond &mdash; always quick to respond and incredibly helpful.",
         "Hugh Koh", "Chief Vision Officer, PMC"),
        ("Bilateral Trade &amp; Commercial Expansion",
         "The impact of RisingPoint&rsquo;s Conversational Intelligence (Chat Assist) is profound. They&rsquo;ve transformed the way we engage with our customers and operate our business, driving growth and success. We&rsquo;re excited to continue this journey of innovation together.",
         "Matthew Barsing", "Vice Chairman, Australia Business Council / MABC"),
        ("Digital Banking &amp; Payment Infrastructure",
         "RisingPoint has been a trusted technology partner in helping us build, transform and scale our critical digital platforms. Their work has included building our settlement platform, integrating key payment rails including PayNet RPP for DuitNow QR Payments, and supporting our AI-powered Merchant Onboarding Platform. What sets RisingPoint apart is their focus on outcomes, not simply technology &mdash; they are responsive, pragmatic and committed to delivering practical solutions that create real value.",
         "Ankur Jakhwal", "CEO, Boost Connect (Large Digital Bank &amp; Wallet)"),
    ]
    quote_cards = "".join(
        f'<figure class="quote-card glass reveal"><span class="tag">{tag}</span>'
        f'<blockquote>{q}</blockquote><cite><b>&mdash; {n}</b><span>{r}</span></cite></figure>'
        for tag, q, n, r in quotes
    )

    thesis_rows = [
        ("Voice &amp; Telephony", "Model Router (Multi-LLM)", "Payment Rescheduled"),
        ("Documents &amp; Email", "Guardrails &amp; PII Redaction", "Policy Issued &amp; Logged"),
        ("ERP / CRM / Core Banking", "State, Memory &amp; Policy", "Dispute Resolved"),
        ("Tickets &amp; Chat", "Tool &amp; Write-Back Exec.", "Case Closed &amp; Audited"),
    ]
    rows = "".join(
        f'<div class="thesis-row"><span>{a}</span><span class="mid">{b}</span><span>{c}</span></div>'
        for a, b, c in thesis_rows
    )

    acc_set_home = "".join([acc_item(q, a) for q, a in FAQ_HOME])

    return f"""
<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy reveal in-view">
      <span class="kicker"><span class="dot"></span>Enterprise Agent Builder&nbsp;&middot;&nbsp;Conversational AI&nbsp;&middot;&nbsp;Fintech Systems&nbsp;&middot;&nbsp;AI Governance.</span>
      <h1 class="display">AI That Turns Into<br><span class="grad-text">Business Action.</span></h1>
      <p class="lede">RisingPoint engineers autonomous agents that don&rsquo;t just answer &mdash; they execute: rescheduling payments, issuing policies, resolving disputes and closing tickets. One platform combining an Enterprise Agent Builder, sub-2s Conversational Voice AI, full-stack Fintech engines, and AI Governance &mdash; built for global leaders across financial services, insurance, retail, and infrastructure.</p>
      <div class="btn-row">
        <a class="btn btn-primary btn-lg" href="{CTA_HREF}">Request an Enterprise AI Audit</a>
        <a class="btn btn-ghost btn-lg" href="{p}capabilities/intelligent-automation.html">Explore Agent Builder Spec</a>
      </div>
      <div class="hero-note">
        {CHECK_ITEM("Zero data retention")}{CHECK_ITEM("EU &middot; GCC &middot; APAC &middot; North America")}{CHECK_ITEM("Sovereign &amp; air-gapped deployments")}
      </div>
    </div>
    <div class="hero-visual reveal" style="--d:150ms">
      <div class="window">
        <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">RISINGPOINT PRODUCTION MESH &mdash; LIVE</span></div>
        <div class="node-engine hero-mesh">{node_engine()}
          <div class="hero-pills">
            <span class="stat-pill">&#9679; LIVE &mdash; AI Governance proxy active</span>
            <span class="stat-pill b">&lt;2s round-trip latency</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="metrics-grid">
      {metric_card("&lt;", "End-to-End Voice &amp; Conversational Latency", "PSTN / SIP / WebRTC real-time voice stack", 'data-count="2.0" data-prefix="&lt;" data-suffix="s"')}
      {metric_card("", "Automated Workflow Execution Accuracy", "Multi-LLM verification &amp; reconciliation loop", 'data-count="98.2" data-suffix="%"', "80ms")}
      {metric_card("", "Platform SLA Uptime Availability", "Managed cloud, sovereign &amp; air-gapped estates", 'data-count="99.9" data-suffix="%"', "160ms")}
      {metric_card("AES-256 / TLS 1.3", "Zero-Trust Cryptographic Standard", "Sub-5ms security proxy on every request", "", "240ms")}
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="glass answer-block reveal">
      <span class="panel-label">Direct Answer</span>
      <p>RisingPoint.io is an AI-native technology enterprise that engineers custom Agentic Ecosystems, sub-2s Autonomous Voice AI, full-stack Fintech platforms, and AI Governance frameworks. Built for high-scale enterprise and mid-market organizations across the EU, GCC, APAC, and North America, RisingPoint replaces static BI dashboards and legacy software with self-correcting autonomous agents secured by sub-5ms zero-trust proxies and 99.9% uptime SLAs.</p>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container center" style="margin-bottom:1.4rem">
    <p style="font-family:var(--mono);font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;color:#6B7684">Trusted by global enterprise &amp; commercial leaders (EU, GCC, APAC &amp; North America)</p>
  </div>
  <div class="container"><div class="logo-grid reveal">{logo_grid}</div></div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">Client Executive Testimonials</span>
    <div class="cards-grid" style="margin-top:2.4rem">{quote_cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="center">
      <span class="eyebrow" style="--d:0ms">Operating Thesis</span>
      <h2 class="section-title reveal">Every deployment executes the same loop.</h2>
      <p class="lede reveal">Unstructured enterprise inputs enter a governed orchestration layer. Verified, logged actions leave it. That loop is the entire platform.</p>
    </div>
    <div class="glass thesis reveal" style="margin-top:2.8rem;padding:1.6rem">
      <div class="thesis-row t-head"><span>Input Data</span><span>Orchestration Layer</span><span>Completed Action</span></div>
      {rows}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Strategic Product &amp; Capability Matrix</span>
    <h2 class="section-title reveal">Four production systems. One platform.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{caps_cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Industries</span>
    <h2 class="section-title reveal">Deployed where the stakes are operational.</h2>
    <div class="cards-grid" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin-top:2.4rem">{inds_cards}</div>
  </div>
</section>

<section class="section-tight">
  <div class="container center" style="margin-bottom:1.2rem">
    <p style="font-family:var(--mono);font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;color:#6B7684">Native integrations across your existing stack</p>
  </div>
  <div class="marquee-wrap">{marquee}</div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">FAQ</span>
    <h2 class="section-title reveal">Questions enterprise buyers always ask.</h2>
    <div class="acc-set" style="margin-top:2.2rem">{acc_set_home}</div>
  </div>
</section>
{cta_band(p, "Put AI into production in 30 days.", "Talk directly with the architects who will engineer your deployment. Defined ROI benchmarks. 99.9% uptime SLA. Live in 30 days.")}
"""


def thesis_css():
    return ""
