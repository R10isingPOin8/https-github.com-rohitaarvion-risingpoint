from layout import acc_item, cta_band, crumb
from layout import BOLT, BRAIN, CHAT, MIC, DB, LOCK, ROUTE, CHECK, SHIELD_SVG


def _page_head(section, current, kicker, title_html, lede, p, extra=""):
    return f"""
<section class="page-hero">
  <div class="container">
    {crumb(section, current)}
    <span class="kicker reveal in-view"><span class="dot"></span>{kicker}</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.3rem,4.4vw,3.6rem)">{title_html}</h1>
    <p class="lede">{lede}</p>
    {extra}
  </div>
</section>
"""


def auto_body(p):
    pillars = [
        (DB, "", "Living Knowledge Base Systems", "Converts unstructured PDFs, deep technical logs, and SOP vaults into secure vector indexes for sub-second accurate queries."),
        (CHAT, "", "Autonomous Enterprise Helpdesks", "Operates a continuous, multi-channel L1/L2 operational resolution layer requiring zero ticketing overhead."),
        (MIC, "", "Voice-Activated Operational Interfaces", "Enterprise Voice AI: field teams interact directly with backend infrastructure through multilingual, voice-driven interfaces optimized for sub-2-second latency transaction routing (PSTN, SIP, WebRTC with native barge-in)."),
        (ROUTE, "", "OmniAI CRM Middleware Engine", "An autonomous layer engineered by RisingPoint that synchronizes operational tasks with CRM pipelines — automated customer-sentiment analyzer, instant ticketing routing, and automated summary generators."),
    ]
    pillar_cards = "".join(
        f'''<article class="cap-card glass reveal">
<span class="icn {cls}">{ic}</span>
<h3>{t}</h3>
<p>{d}</p>
<div class="stat-line">{pills}</div>
</article>'''
        for (ic, cls, t, d), pills in zip(
            pillars,
            [
                '<span class="stat-pill">Vector indexes · sub-second queries</span>',
                '<span class="stat-pill">L1/L2 · zero overhead</span>',
                '<span class="stat-pill">&lt;2s routing latency</span><span class="stat-pill v">PSTN · SIP · WebRTC</span>',
                '<span class="stat-pill b">Salesforce-native sync</span>',
            ],
        )
    )

    faq = acc_item(
        "Can voice-activated interfaces handle noisy operational environments or regional accents?",
        "Yes. Our voice systems use localized noise-cancellation filtering combined with fine-tuned domain-specific acoustic models trained on industry terminology and regional dialects to maintain over 95% intent recognition accuracy in field conditions."
    )

    return _page_head(
        "Capabilities", "Intelligent Automation",
        "Emerald Node · AI that works in Production.",
        "Systems Automation &amp;<br>Process Intelligence.",
        "Eliminate fragmented manual workflows. We translate static Standard Operating Procedures (SOPs), documentation matrices, and unorganized technical logs into a live, deterministic AI execution layer designed to run 24/7 with zero manual data-entry errors.",
        p,
        extra='<div class="btn-row"><a class="btn btn-primary" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a></div>'
    ) + f"""
<section class="section" style="padding-top:var(--sect-pad)">
  <div class="container">
    <span class="eyebrow">Capability Pillars</span>
    <h2 class="section-title reveal">From static SOP vaults to a living execution layer.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{pillar_cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Before / After</span>
    <h2 class="section-title reveal">The same process. Rewired.</h2>
    <div class="split-2" style="margin-top:2.4rem">
      <div class="panel glass reveal">
        <span class="panel-label">Legacy Workflow — Manual</span>
        <div class="tangled">
          <svg viewBox="0 0 400 240" aria-hidden="true">
            <g fill="rgba(255,255,255,.22)">
              <circle cx="60" cy="50" r="5"/><circle cx="200" cy="34" r="5"/><circle cx="340" cy="56" r="5"/>
              <circle cx="46" cy="130" r="5"/><circle cx="210" cy="120" r="5"/><circle cx="352" cy="128" r="5"/>
              <circle cx="72" cy="206" r="5"/><circle cx="196" cy="212" r="5"/><circle cx="330" cy="198" r="5"/>
            </g>
            <g class="flow-path grayed slow">
              <path d="M60 50 C140 90 260 10 340 56"/>
              <path d="M340 56 C250 60 120 190 46 130"/>
              <path d="M200 34 C160 120 280 170 196 212"/>
              <path d="M46 130 C130 150 300 90 352 128"/>
              <path d="M72 206 C120 150 290 170 330 198"/>
              <path d="M60 50 C90 140 150 220 196 212"/>
              <path d="M340 56 C320 140 260 230 72 206"/>
            </g>
          </svg>
        </div>
        <p style="color:var(--dim);font-size:.85rem;margin-top:.8rem">Messy email threads · scattered spreadsheets · lost tickets · silent SLA breaches.</p>
      </div>
      <div class="panel glass good reveal" style="--d:120ms">
        <span class="panel-label">RisingPoint Automated Layer — Live</span>
        <svg class="trace-svg" viewBox="0 0 400 240" aria-hidden="true">
          <defs><marker id="tip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L8 4L0 8z" fill="#00E699"/></marker></defs>
          <g font-family="var(--mono)" font-size="10" fill="#B9EED6">
            <rect x="16" y="26" width="108" height="30" rx="8" fill="rgba(0,230,153,.06)" stroke="rgba(0,230,153,.35)"/>
            <text x="70" y="45" text-anchor="middle">Documents In</text>
            <rect x="146" y="105" width="118" height="30" rx="8" fill="rgba(0,230,153,.1)" stroke="#00E699"/>
            <text x="205" y="124" text-anchor="middle">Vector Parsing</text>
            <rect x="286" y="184" width="100" height="30" rx="8" fill="rgba(0,230,153,.06)" stroke="rgba(0,230,153,.35)"/>
            <text x="336" y="203" text-anchor="middle">ERP Update</text>
          </g>
          <path class="flow-path" marker-end="url(#tip)" d="M124 48 C160 66 176 84 196 103"/>
          <path class="flow-path slow" marker-end="url(#tip)" d="M232 133 C264 152 292 172 306 182"/>
        </svg>
        <p style="color:var(--muted);font-size:.85rem;margin-top:.8rem">Clean document ingestion → vector parsing → verified ERP updates, traced by glowing emerald execution paths.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="window reveal">
      <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">OMNAI CRM MIDDLEWARE — LIVE TICKET FEED</span></div>
      <div class="chat-split" style="padding:1.4rem">
        <div class="stack">
          <div class="glass" style="padding:1.1rem 1.2rem;border-radius:14px">
            <small style="color:var(--dim);font-size:.7rem;text-transform:uppercase;letter-spacing:.14em;display:block;margin-bottom:.45rem">Inbound · Customer Email</small>
            <b style="font-size:.92rem">“Re: Delayed shipment — PO #A-2941”</b>
            <p style="color:var(--muted);font-size:.84rem;margin-top:.4rem">“Team, thanks for the quick response last time. Our line stops Friday without the missing valves — can you confirm dispatch and update the case?”</p>
          </div>
          <div class="stat-line">
            <span class="stat-pill">Intent: escalation-prevention</span>
            <span class="stat-pill b">Sentiment: 94% positive</span>
            <span class="stat-pill v">SLA risk detected</span>
          </div>
        </div>
        <ul class="agent-log">
          <li><span class="t">12:02:11</span>inbound_email received · cust#8842 (Gulf region)</li>
          <li><span class="t">12:02:11</span>entities extracted → order #A-2941 · $18,240 · Friday deadline</li>
          <li><span class="t">12:02:12</span>sentiment analyzer → <span class="ok">94% positive</span></li>
          <li><span class="t">12:02:12</span>Salesforce case auto-created · priority raised · summary generated</li>
          <li><span class="t">12:02:12</span><span class="badge-ok">120ms</span> CRM write-back complete — zero human touch</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Capability FAQ</span>
    <div class="acc-set">{faq}</div>
  </div>
</section>
{cta_band(p, "Retire the manual bottleneck.", "See your own SOPs running as a deterministic execution layer. Defined KPIs. Zero data-entry errors.")}
"""


def bi_body(p):
    flow = """
<div class="flow-row glass reveal" style="padding:1.4rem">
  <div class="flow-can"><b>Bronze Layer</b><span>Raw Storage</span></div>
  <span class="flow-arrow">→</span>
  <div class="flow-can"><b>Silver Layer</b><span>Cleansed &amp; Validated</span></div>
  <span class="flow-arrow">→</span>
  <div class="flow-can gold"><b>Gold Layer</b><span>Curated Analytics</span></div>
</div>"""

    table = """
<div class="table-wrap reveal" style="margin-top:1.4rem">
<table class="data-table">
<thead><tr><th>Pipeline Layer</th><th>Input Data Types</th><th>Processing &amp; Validation</th><th>Target Output &amp; Endpoints</th></tr></thead>
<tbody>
<tr><td>Bronze<br><small style="color:var(--dim);font-weight:400">Raw Storage</small></td><td>Unstructured files, raw transaction logs, CSV matrices, RDBMS, ERPs (SAP, JD Edwards).</td><td>Raw ingestion, immutable storage, partitioned staging.</td><td>Secure raw storage buckets.</td></tr>
<tr><td>Silver<br><small style="color:var(--dim);font-weight:400">Cleansed &amp; Validated</small></td><td>Semi-structured and structured operational feeds.</td><td>Schema-conforming records, deduplicated pipelines, automated quality validation.</td><td>ISO-aligned clean data indexes.</td></tr>
<tr><td>Gold<br><small style="color:var(--dim);font-weight:400">Curated Analytics</small></td><td>Business-ready analytics assets.</td><td>Multi-LLM verification scoring, role-based data masking, real-time aggregation.</td><td>Power BI/Fabric, Tableau, Snowflake, Conversational SQL Assistants.</td></tr>
</tbody>
</table>
</div>"""

    bars = [
        (78, "NA", ""), (52, "EU", "alt"), (64, "APAC", ""), (38, "LATAM", ""),
        (88, "MEA", "alt"), (44, "GC", ""),
    ]
    bars_html = "".join(
        f'<div class="bar {cls}" style="--h:{h}%;animation-delay:{i*90}ms"><small>{lb}</small></div>'
        for i, (h, lb, cls) in enumerate(bars)
    )

    return _page_head(
        "Capabilities", "BI &amp; Analytics",
        "Emerald Node · AI that works in Production.",
        "Distributed Enterprise Intelligence &amp; Analytics.",
        "Establish a reliable, single source of truth across all global operational branches. We engineer high-performance Cloud Data Lakehouse infrastructures that unify legacy databases and streaming transactions into interactive, real-time KPI and revenue command modules.",
        p,
        extra='<div class="btn-row"><a class="btn btn-primary" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a></div>'
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Data Lakehouse Pipeline</span>
    <h2 class="section-title reveal">Bronze → Silver → Gold.</h2>
    {flow}{table}
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="window reveal">
      <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">CONVERSATIONAL DATA ASSISTANT — GOLD LAYER WORKSPACE</span></div>
      <div class="chat-split" style="padding:1.4rem">
        <div class="stack">
          <div class="chat-bubble">Analyze regional overstock liabilities against active shipping delays.</div>
          <ul class="agent-log" style="border:none">
            <li><span class="t">sql-gen</span>SELECT region, SUM(overstock_value) … JOIN delays_active</li>
            <li><span class="t">policy</span>role-based masking applied · 2 columns restricted</li>
            <li><span class="t">verify</span><span class="ok">multi-LLM score 0.98 — result certified</span></li>
          </ul>
        </div>
        <div class="chart-panel glass">
          <span class="panel-label">Overstock liability vs active delays — by region</span>
          <div class="bars">{bars_html}</div>
          <p style="color:var(--dim);font-size:.72rem;margin-top:2rem;font-family:var(--mono)">live aggregation · refreshed every 30s</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="split-2">
      <div class="cap-card glass reveal">
        <span class="icn">{CHAT}</span>
        <h3>Feature Focus — Conversational Data Assistant</h3>
        <p>Allows natural-language SQL queries directly over Gold Layer storage, providing instant visual charts with role-based data masking enforced at query time.</p>
      </div>
      <div class="cap-card glass reveal" style="--d:120ms">
        <span class="icn blue">{DB}</span>
        <h3>Your stack, unified — not replaced.</h3>
        <p>Lakehouse outputs stream straight into Power BI / Fabric, Tableau, and Snowflake endpoints while legacy ERPs keep writing history untouched.</p>
        <div class="stat-line"><span class="stat-pill b">Power BI / Fabric</span><span class="stat-pill">Tableau</span><span class="stat-pill v">Snowflake</span></div>
      </div>
    </div>
  </div>
</section>
{cta_band(p, "One source of truth. Every branch.", "Engineer a lakehouse your executives query in plain English — with governance built into every layer.")}
"""


def scm_body(p):
    l1 = [
        ("Demand Forecasting Engine", "Predictive statistical analysis across SKUs, seasons and corridors."),
        ("Supplier Risk & Reliability Index", "Continuous scoring of vendor performance and delivery variance."),
        ("Safety Stock Optimization", "Buffer levels tuned to service-level targets and lead-time volatility."),
        ("Spatial Warehouse Layout Optimization", "Pick-path and placement intelligence for throughput gains."),
    ]
    l2 = [
        ("Autonomous Forecast Correction & Replenishment Agent", "Detects drift, corrects plans and triggers purchase orders automatically."),
        ("Dynamic Stock Transfer Agent", "Rebalances inventory across nodes as demand signals shift."),
        ("Automated 3-Way Invoice Matching Agent", "Invoices ↔ orders ↔ receipts reconciled without human touch."),
        ("Automated Dispute Handling Agent", "Opens, evidences and resolves merchant billing disputes autonomously."),
    ]
    fl = lambda items: "".join(
        f'''<div class="feature-item"><span class="fi-ic">{CHECK}</span><div><h3>{t}</h3><p>{d}</p></div></div>'''
        for t, d in items
    )

    return _page_head(
        "Capabilities", "Supply Chain AI",
        "Emerald Node · AI that works in Production.",
        "Two-Layer Autonomous Supply Chain &amp; Procurement Architecture.",
        "Move from reactive tracking to self-executing supply chains. Our SCM orchestration engines combine predictive statistical analysis with autonomous agent task execution and multi-model ledger validation.",
        p,
        extra='<div class="btn-row"><a class="btn btn-primary" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a></div>'
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Architecture Layers</span>
    <h2 class="section-title reveal">Layer 1 augments. Layer 2 executes.</h2>
    <div class="split-2" style="margin-top:2.4rem;align-items:start">
      <div class="panel glass reveal">
        <span class="panel-label">Layer 1 — Augmentative AI</span>
        <div class="feature-list">{fl(l1)}</div>
      </div>
      <div class="panel glass reveal" style="--d:120ms;border-color:rgba(0,230,153,.28)">
        <span class="panel-label">Layer 2 — Agentic AI · Digital Workers</span>
        <div class="feature-list">{fl(l2)}</div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="two-col">
      <div class="reveal">
        <span class="eyebrow">Procurement Validation</span>
        <h2 class="section-sub">Automated B2B Procurement Ledger Validation.</h2>
        <p class="lede">An advanced processing engine that parses unstructured document streams — contracts, invoices, delivery receipts — cross-references terms against live ERP nodes, and resolves merchant billing disputes autonomously.</p>
        <p class="lede" style="margin-top:.9rem"><strong style="color:#fff">Multi-LLM Verification:</strong> every reconciliation is scored by more than one model before write-back. Disagreements above threshold escalate to a human reviewer with source documents attached.</p>
        <div class="stat-line">
          <span class="stat-pill">75% faster vendor-dispute processing</span>
          <span class="stat-pill v">100s of hours reclaimed per cycle</span>
        </div>
      </div>
      <div class="window reveal" style="--d:120ms">
        <div class="win-chrome"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-title">DEMAND VARIANCE — PREDICTIVE VS ACTUAL</span></div>
        <svg viewBox="0 0 300 170" style="background:transparent">
          <g stroke="rgba(255,255,255,.06)"><path d="M0 42H300M0 84H300M0 126H300"/></g>
          <path d="M8 132 C50 116 74 122 104 92 C136 60 158 74 186 54" fill="none" stroke="#00E699" stroke-width="2.2" stroke-linecap="round"/>
          <path d="M186 54 C216 40 244 32 292 20" fill="none" stroke="#8B5CF6" stroke-width="2" stroke-dasharray="4 6" stroke-linecap="round"/>
          <circle cx="186" cy="54" r="4" fill="#00E699"/>
          <text x="14" y="158" font-family="var(--mono)" font-size="9" fill="#5E6B79">ACTUAL DEMAND</text>
          <text x="196" y="158" font-family="var(--mono)" font-size="9" fill="#8B5CF6">FORECAST CORRECTION</text>
        </svg>
        <ul class="agent-log" style="padding:0 1.2rem 1.2rem">
          <li><span class="t">09:41:07</span><span class="badge-ok">AGENT</span> PO #49201 generated</li>
          <li><span class="t">09:41:08</span>3-Way Match Verified — <span class="ok">98.2% accuracy score</span></li>
          <li><span class="t">09:41:09</span>Score-gated ERP write-back complete</li>
          <li><span class="t">09:41:11</span>D-7741 escalated → reviewer (consensus 0.69 &lt; 0.75)</li>
          <li><span class="t">09:41:12</span>Cycle closed · 214 documents parsed</li>
        </ul>
      </div>
    </div>
  </div>
</section>
{cta_band(p, "Self-executing supply chains.", "Put predictive forecasting and autonomous digital workers into your procurement loop — with multi-model verification gating every write.")}
"""


def gov_body(p):
    pillars = [
        (BRAIN, "", "Multi-LLM Orchestration Layer", "A proprietary layer that decouples enterprise business logic from public API variance, absorbing new flagship models without breaking compliance or forcing code rewrites."),
        (SHIELD_SVG, "", "Explainable Automations & Audit Logs", "Human-readable reasoning attached to every action and written to an immutable ledger — inputs, model version, and business logic preserved forever."),
        (LOCK, "violet", "Cryptographic Protocol Armor", "AES-256 encryption at rest and TLS 1.3 in-transit pipelines seal database payloads and API handshakes end-to-end."),
        (CHECK, "blue", "Regulatory Alignment Framework", "Native mapping to GDPR, PDPA, HIPAA, Swiss FADP, SOC 2, QCMA, NDMO, and SAMA frameworks — evidence generated continuously, not assembled annually."),
    ]
    pillar_cards = "".join(
        f'''<article class="cap-card glass reveal"><span class="icn {cls}">{ic}</span><h3>{t}</h3><p>{d}</p></article>'''
        for ic, cls, t, d in pillars
    )

    rows = [
        ("Payment Rescheduled", "Voice Agent · Collections",
         "caller_id=+971••••4921 · account=LN-88213 · intent=reschedule · promised_date=2026-09-04",
         "v4.2-Audit · GPT-4o + Claude 3.5 Sonnet cross-check",
         "IF intent == reschedule AND risk_score < 0.35 THEN write promise_to_pay(account, date) AND send SMS confirmation.",
         "eyJhbGciOiJFZERTQSJ9.UjBzaEF1ZGl0VG9rZW5fUmlzaW5nUG9pbnRfOTIxNA",
         "EXPLAINABLE INDEX · 0.97"),
        ("Ledger Line Corrected", "Procurement Validation",
         "invoice=INV-30921 · po=#49201 · delta=−$412.90 · terms=Net-45",
         "v4.2-Audit · dual-model reconciliation scoring",
         "IF abs(invoice_total − (po_total − credits)) > tolerance THEN propose correction AND require dual-model consensus.",
         "eyJhbGciOiJFZERTQSJ9.RGVkX0xlZGdlcl9WZXJpZmljYXRpb25fNDkyMDFfMg",
         "EXPLAINABLE INDEX · 0.94"),
        ("Dispute Escalated to Human Reviewer", "Vendor Billing",
         "dispute=D-7741 · consensus=0.69 · threshold=0.75 · source_docs=4 attached",
         "v4.2-Audit · disagreement above threshold",
         "IF consensus_score < threshold THEN route_to_human_reviewer WITH source_documents ATTACHED.",
         "eyJhbGciOiJFZERTQSJ9.RXNjYWxhdGlvbl9Ub2tlbl9EPTc3NDFfUHJvb2Y",
         "EXPLAINABLE INDEX · 0.99"),
        ("Case Closed & Logged", "Autonomous Helpdesk L1",
         "ticket=HD-55210 · kb_hits=3 · resolution_confidence=0.96",
         "v4.2-Audit · helpdesk resolution policy",
         "WHEN resolution_confidence ≥ 0.9 THEN close_ticket() AND append_summary(customer_facing=true).",
         "eyJhbGciOiJFZERTQSJ9.SGVscGRlc2tfQ2xvc2VfSEQ1NTIxMF9zdW1tYXJ5",
         "EXPLAINABLE INDEX · 0.96"),
    ]
    rows_html = "".join(
        f'''<button class="inspect-row" data-title="{t}" data-input="{inp}" data-model="{mod}" data-logic="{log}" data-hash="{h}" data-metric="{m}">
<span class="st"></span><span><b>{t}</b><small>{cat}</small></span><span class="go">OPEN INDEX →</span></button>'''
        for t, cat, inp, mod, log, h, m in rows
    )

    return _page_head(
        "Capabilities", "AI Governance",
        "Emerald Node · AI that works in Production.",
        "Audit-Ready Enterprise AI Governance &amp; Safety.",
        "Governance is integrated directly into our core code. Every decision, automated data manipulation, and autonomous agent routing writes a permanent, human-readable justification log.",
        p,
        extra='<div class="btn-row"><a class="btn btn-primary" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a></div>'
    ) + f"""
<section class="section">
  <div class="container">
    <span class="eyebrow">Pillars of Governance &amp; System Safety</span>
    <h2 class="section-title reveal">Compliance you can replay, not reconstruct.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{pillar_cards}</div>
    <div class="stat-line" style="margin-top:1.6rem">
      <span class="stat-pill v">GDPR</span><span class="stat-pill v">PDPA</span><span class="stat-pill v">HIPAA</span>
      <span class="stat-pill v">Swiss FADP</span><span class="stat-pill b">SOC 2</span><span class="stat-pill b">QCMA</span>
      <span class="stat-pill b">NDMO</span><span class="stat-pill b">SAMA</span>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Interactive Compliance Inspector</span>
    <h2 class="section-title reveal">Open any decision. Read its reasoning.</h2>
    <p class="lede reveal">Every system action carries an immutable justification log. Select an event to inspect its full explainable index.</p>
    <div class="inspector-list" style="margin-top:2rem;max-width:44rem">{rows_html}</div>
  </div>
</section>

<div class="overlay" id="overlay"></div>
<aside class="drawer" id="drawer" aria-label="Explainable index detail">
  <div class="drawer-head">
    <div>
      <span class="panel-label">Regulator Compliance Metric</span>
      <h3 id="d-title" style="font-size:1.12rem;color:#fff;line-height:1.3">—</h3>
      <span class="stat-pill" style="margin-top:.6rem;display:inline-flex" id="d-metric">—</span>
    </div>
    <button class="drawer-close" aria-label="Close panel"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  </div>
  <dl>
    <div><dt>Input Parameters</dt><dd id="d-input">—</dd></div>
    <div><dt>Model Version</dt><dd id="d-model">—</dd></div>
    <div><dt>Plain-Text Logic</dt><dd id="d-logic" style="font-family:var(--mono);font-size:.78rem;background:#050B09;border:1px solid var(--line);border-radius:10px;padding:.8rem">—</dd></div>
    <div><dt>Tamper-Proof Verification Hash · JWT / AES-256</dt><dd class="hash" id="d-hash">—</dd></div>
  </dl>
</aside>
{cta_band(p, "Governance isn't a report. It's the runtime.", "Deploy agents whose every action is logged, scored and replayable for any regulator — by design.")}
"""
