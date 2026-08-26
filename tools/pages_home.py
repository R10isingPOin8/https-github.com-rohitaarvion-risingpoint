import math

from layout import (acc_item, metric_card, cta_band, CHECK, BOLT, DB, ROUTE,
                    LOCK, CAPS, INDS)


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


CHECK_ITEM = lambda t: f'<span>{CHECK}{t}</span>'


def body(p):
    caps_cards = ""
    icons = [BOLT, DB, ROUTE, LOCK]
    icls = ["", "blue", "violet", ""]
    for i, (slug, name, sub) in enumerate(CAPS):
        caps_cards += f'''<a class="cap-card glass reveal" href="{p}capabilities/{slug}.html">
<span class="icn {icls[i]}">{icons[i]}</span>
<h3>{name}</h3>
<p>{sub}. Engineered for production with defined ROI benchmarks and audit-ready execution.</p>
<span class="card-link">Explore capability</span>
</a>'''

    ind_tags = ["Energy & Utilities", "Automotive & OEM", "FMCG & Distribution", "Financial Services & Insurance", "Travel & Retail"]
    ind_subs = [
        "Upstream asset analytics, multilingual HSE voice reporting and fuel intake logistics.",
        "Non-disruptive AI layers bridging mainframes with dynamic demand analytics.",
        "Five managed digital workers across inventory, routing and invoicing.",
        "Core payment middleware, automated underwriting and sub-second anti-fraud switching.",
        "Dynamic pricing elasticity, automated booking workers and hyper-personalization.",
    ]
    inds_cards = "".join(
        f'''<a class="industry-card glass reveal" href="{p}industries/{slug}.html">
<span class="tag">{tag}</span>
<h3>{name}</h3>
<p>{ind_subs[i]}</p>
</a>'''
        for i, ((slug, name, _), tag) in enumerate(zip(INDS, ind_tags))
    )

    mq = ["SAP", "Salesforce", "Oracle", "Azure", "Snowflake", "AWS", "Genesys", "Avaya", "Microsoft Dynamics 365", "Databricks"]
    marquee = '<div class="marquee-track">' + "".join(f'<span class="mq-chip">{m}</span>' for m in mq) + "</div>"

    thesis_rows = [
        ("Voice & Telephony", "Model Router (Multi-LLM)", "Payment Rescheduled"),
        ("Documents & Email", "Guardrails & Redaction", "Ledger Line Corrected"),
        ("ERP / CRM Records", "State, Memory & Policy", "Dispute Resolved"),
        ("Tickets & Chat", "Tool & Write-Back Exec.", "Case Closed & Logged"),
    ]
    rows = "".join(
        f'<div class="thesis-row"><span>{a}</span><span class="mid">{b}</span><span>{c}</span></div>'
        for a, b, c in thesis_rows
    )

    faqs = acc_set_home = "".join([
        acc_item("How does RisingPoint achieve a “Live in 90 Days” deployment timeline without breaking our existing infrastructure?",
                 "We build non-disruptive middleware and API integration layers on top of your legacy systems. By connecting directly to your existing SAP, Salesforce, Oracle, or custom databases via secure connectors, we run parallel automated workflows that go live without requiring a multi-year rip-and-replace project."),
        acc_item("How do you handle data privacy and prevent LLMs from training on our proprietary data?",
                 "Zero enterprise data is ever used to train public models. We deploy zero-retention API endpoints and private, dedicated model instances where your data is encrypted at rest (AES-256) and in transit (TLS 1.3). Your proprietary data, knowledge bases, and logs remain 100% your intellectual property."),
        acc_item("How are ROI benchmarks set and verified before implementation?",
                 "During our initial technical scoping phase, we define clear quantitative Key Performance Indicators (KPIs)—such as reducing manual processing hours, decreasing error rates, or lowering fleet logistics expenses. Contractual milestones are mapped directly to these verified operational metrics."),
    ])

    return f"""
<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy reveal in-view">
      <span class="kicker"><span class="dot"></span>Emerald Node&nbsp;·&nbsp;AI that works in Production.</span>
      <h1 class="display">Production-Grade Enterprise AI.<br><span class="grad-text">Live in 90 Days.</span></h1>
      <p class="lede">Full-stack AI automation, autonomous voice agents, and distributed data lakehouses configured to your exact tech stack, compliance protocols, and operational workflows — with defined ROI benchmarks.</p>
      <div class="btn-row">
        <a class="btn btn-primary btn-lg" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a>
        <a class="btn btn-ghost btn-lg" href="{p}case-studies.html">View Live Case Studies</a>
      </div>
      <div class="hero-note">
        {CHECK_ITEM("Zero data retention")}{CHECK_ITEM("Multi-cloud & sovereign VPC")}{CHECK_ITEM("ROI-benchmarked contracts")}
      </div>
    </div>
    <div class="hero-visual reveal" style="--d:150ms">
      <div class="window">
        <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">RISINGPOINT PRODUCTION MESH — LIVE</span></div>
        <div class="node-engine" style="position:relative">{node_engine()}
          <span class="stat-pill" style="position:absolute;left:12px;bottom:12px;background:rgba(2,18,12,.75)">● LIVE — Multi-LLM verification active</span>
          <span class="stat-pill b" style="position:absolute;right:12px;bottom:12px;background:rgba(2,18,12,.75)">&lt;2s round-trip latency</span>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="metrics-grid">
      {metric_card("", "First-Contact & Resolution Accuracy", "Multi-LLM verification & reconciliation loop", 'data-count="98.2" data-suffix="%"')}
      {metric_card("", "Platform Uptime Commitment", "Multi-cloud, VPC & sovereign private deployments", 'data-count="99.9" data-suffix="%"', "80ms")}
      {metric_card("&lt;", "Process & Voice Round-Trip Latency", "PSTN / SIP / WebRTC voice & real-time APIs", 'data-count="2" data-prefix="&lt;" data-suffix="s"', "160ms")}
      {metric_card("40–60%", "Processing Acceleration", "Time cut within 90 days via workflow engines", "", "240ms")}
    </div>
  </div>
</section>

<section class="section">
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
    <span class="eyebrow">Capabilities</span>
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
{cta_band(p)}
"""


def thesis_css():
    return ""
