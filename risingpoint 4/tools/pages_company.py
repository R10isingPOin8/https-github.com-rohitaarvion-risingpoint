from layout import acc_item, cta_band, crumb, metric_card, CTA_HREF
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


CASES = [
    ("Case 01 &middot; Fintech", "AI-Powered Neo-Banking &amp; LLM Financial Assistant",
     "Multinational Digital Bank &amp; Consumer Fintech (APAC &amp; GCC).",
     "High customer friction in balance inquiries, currency exchange, and credit card management via traditional mobile banking menus.",
     "Integrated RisingPoint AI Digital Assistant (LLM/NLP) supporting 60+ languages with personalized financial wellness dashboards and multi-currency virtual card issuance.",
     ["74% automated query resolution", "3x daily active engagement", "Zero breaches over 15M+ transaction queries"]),
    ("Case 02 &middot; Fintech", "Automated AI Debt Collections &amp; Behavioral Decisioning",
     "Regional Consumer Lending Institution.",
     "Escalating collection costs and low Promise-to-Pay (PTP) fulfillment rates using manual call centre methods.",
     "Deployed the RisingPoint AI Collections Engine with automated multi-channel voice/SMS outreach and real-time behavioral decisioning.",
     ["48% boost in loan recovery", "40% reduction in manual effort", "3.2x higher PTP capture rate"]),
    ("Case 03 &middot; Payments", "Real-Time Fraud &amp; Risk AI with DuitNow QR Settlement",
     "Tier-1 Merchant Aggregator &amp; Payment Gateway.",
     "High fraud losses during peak dynamic QR transaction spikes and complex multi-merchant settlement reconciliation.",
     "Implemented sub-second Fraud &amp; Risk AI alongside a PayNet-certified DuitNow QR ISO 8583 gateway and automated settlement engine.",
     ["Sub-second scoring across 5M+ daily transactions", "99.99% settlement accuracy", "85% faster merchant payouts"]),
    ("Case 04 &middot; Insurance", "End-to-End Insurance Agentic Sales &amp; Document AI",
     "Major Property &amp; Casualty Insurer.",
     "Manual underwriting validation and fragmented sales agent distribution caused 5-day delays in policy issuance and compliance audit risk.",
     "Constructed a custom Insurance Agentic Workflow for lead qualification, dynamic pricing, automated underwriting verification, and embedded AI Governance for immutable compliance logging.",
     ["Issuance cut from 5 days to 3 minutes", "100% regulatory compliance audit score", "34% growth in agent network productivity"]),
    ("Case 05 &middot; Luxury Retail", "Omnichannel Luxury Retail &amp; ERP Automation",
     "Valiram Group &mdash; luxury brands across Southeast Asia including Tumi and Victoria&rsquo;s Secret.",
     "High volume across chat and voice regarding store inventory, order edits, and VIP loyalty requests created service delays.",
     "Deployed Conversational Agentic AI connected directly to SAP ERP for real-time inventory lookups and automated order modifications.",
     ["84% reduction in customer queue times", "31% increase in cross-sell conversion", "Sub-5ms security proxy protection"]),
    ("Case 06 &middot; Trade &amp; Commerce", "Cross-Border Trade &amp; Business Association Workflows",
     "Bilateral Trade Association (Australia Business Council / MABC).",
     "Complex trade inquiries, document verification, and business matching required heavy administrative resources.",
     "Multi-document intelligence built to process trade queries, parse verification files, and route member requests.",
     ["98.2% automated resolution accuracy", "Turnaround from 3 business days to under 2 minutes"]),
    ("Case 07 &middot; Insurance", "Conversational Intelligence &amp; Chat Assist for P&amp;C Distribution",
     "Leading Property &amp; Motor Insurance Group.",
     "High volumes of customer and prospect enquiries were impacting sales conversion, customer support response times, and policy review engagement.",
     "Conversational Intelligence and Chat Assist for real-time customer prospecting, sales engagement, support, and personalized policy reviews.",
     ["18% increase in quote-to-conversion", "41% faster customer response times", "94% customer satisfaction"]),
]

ROSTER = [
    ("Liberty Insurance", "P&amp;C Insurance Distribution &amp; Conversational Intelligence"),
    ("Kurnia Insurans", "Underwriting &amp; Claims Process Automation"),
    ("xtralife", "Analytics &amp; Business Intelligence"),
    ("COACH", "Retail Automation &amp; Omnichannel Agent Workflows"),
    ("PMC", "AI Campaign Intelligence &amp; Data Ingestion Agents"),
    ("Boost", "Fintech, Digital Wallet &amp; Payment Ecosystems"),
    ("Edgepoint Infrastructure", "Telecom Infrastructure &amp; Operational Telemetry"),
    ("Valiram Group", "Luxury Retail ERP &amp; Conversational Agentic AI"),
    ("Axiata", "Enterprise Telecom &amp; Digital Services"),
    ("Australia Business Council / MABC", "Cross-Border Trade &amp; Member Workflows"),
]

QUOTES = [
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
     "RisingPoint has been a trusted technology partner in helping us build, transform and scale our critical digital platforms. Their work has included building our settlement platform, integrating key payment rails including PayNet RPP for DuitNow QR Payments, and supporting our AI-powered Merchant Onboarding Platform. Throughout these engagements, RisingPoint has demonstrated strong technical expertise, agility and a deep understanding of our business and technology requirements. What sets RisingPoint apart is their focus on outcomes, not simply technology &mdash; they are responsive, pragmatic and committed to delivering practical solutions that create real value.",
     "Ankur Jakhwal", "CEO, Boost Connect (Large Digital Bank &amp; Wallet)"),
]


def case_body(p):
    cards = "".join(
        f'<article class="case-card glass reveal"><span class="idx">{tag}</span><h3>{title}</h3>'
        f'<p><b style="color:#fff">Client.</b> {client}</p>'
        f'<p><b style="color:#fff">Challenge.</b> {ch}</p>'
        f'<p><b style="color:#fff">Solution.</b> {sol}</p>'
        f'<div class="case-results">{"".join(f"<span>{r}</span>" for r in res)}</div></article>'
        for tag, title, client, ch, sol, res in CASES
    )
    quote_cards = "".join(
        f'<figure class="quote-card glass reveal"><span class="tag">{tag}</span>'
        f'<blockquote>{q}</blockquote><cite><b>&mdash; {n}</b><span>{r}</span></cite></figure>'
        for tag, q, n, r in QUOTES
    )

    m1 = _metric("Automated Resolution Accuracy", "Multi-LLM verification &amp; reconciliation loop",
                 'data-count="98.2" data-suffix="%"', "0ms")
    m2 = _metric("Increase in Loan Recovery Rates", "Behavioral decisioning &amp; DPD segmentation",
                 'data-prefix="+" data-count="48" data-suffix="%"', "80ms")
    m3 = _metric("Platform SLA Uptime Availability", "Managed cloud, sovereign &amp; air-gapped estates",
                 'data-count="99.9" data-suffix="%"', "160ms")
    m4 = _metric("Max Round-Trip Voice Latency", "PSTN / SIP / WebRTC voice stack",
                 'data-prefix="&lt;" data-count="2.0" data-suffix="s"', "240ms")

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Case Studies &amp; ROI")}
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io&nbsp;&middot;&nbsp;AI-Native Enterprise Engineering.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Enterprise AI &amp; Fintech Deployments in Active Production.</h1>
    <p class="lede">Quantified case studies detailing how leading enterprises use RisingPoint to deploy Agent Builders, Fintech platforms, Insurance distribution workflows, and Conversational AI across the EU, GCC, APAC and North America.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="metrics-grid">{m1}{m2}{m3}{m4}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Expanded Enterprise Case Studies</span>
    <h2 class="section-title reveal">Seven deployments. Measured outcomes.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{cards}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Client Executive Testimonials</span>
    <div class="cards-grid" style="margin-top:2.4rem">{quote_cards}</div>
  </div>
</section>

{cta_band(p, "Your benchmark could be next.", "Bring us one manual workflow. We will return a production deployment with contractually mapped ROI in 30 days.")}
"""


def team_body(p):
    people = [
        ("RM", "Rajesh Melwani", "Founder &amp; Chief Executive Officer",
         "Rajesh Melwani is a veteran technology entrepreneur and MIT-trained innovator specializing in enterprise automation, Agent Builders, and production AI Governance. Over a two-decade career, he has worked closely with and led high-impact global enterprise programmes for industry leaders including Uber, Equinix, StubHub, Zara, Canon, and SC Johnson, alongside other Fortune 500 and Big Tech firms. Grounded in top global IT-outsourcing giants and backed by a successful venture exit, Rajesh guides organizations across Fintech, Healthcare, Retail, and Insurance through complex digital transformations, building compliant, high-availability AI ecosystems."),
        ("TM", "Dr. Tanushka Mansukhani", "Insurtech &amp; Healthcare Strategy Director",
         "Dr. Tanushka Mansukhani serves as Head of Healthcare Accounts Strategy at RisingPoint, guiding client-partners at the intersection of medicine, management, and technology. With a medical background and over two decades of experience in clinical practice and healthcare leadership, she brings a grounded, systems-level perspective to AI innovation, driving smarter delivery models and accessible care solutions."),
        ("AS", "Aparup Sengupta", "Senior Advisor &amp; Corporate Governance",
         "Serial entrepreneur and Founder &amp; Chairman of AAJ Global Group. Former Executive Chairman &amp; Global CEO of Startek &amp; Minacs, and former Global CEO of Aegis. Aparup has spearheaded multi-billion-dollar corporate transformations, 18+ cross-border acquisitions, and global expansions across 13+ countries. Recognized as Corporate Dealmaker of the Year (Asia), CEO of the Year (ET), IAOP Powerhouse 25, and Global Indian of the Year."),
        ("MK", "Mohit Kumar", "Senior Advisor &amp; Strategic Partnerships",
         "30 years of Asia-Pacific and international leadership experience across engineering, complex infrastructure, and environmental sustainability markets. Specializes in scaling multidisciplinary teams, double-digit organic growth, and strategic M&amp;A execution to enable enterprise expansion across global territories."),
        ("RL", "Roshan L.", "Senior Director of AI &amp; Data Architecture",
         "Leads the strategic evolution of RisingPoint&rsquo;s AI engine, MLOps, and enterprise data ecosystems. Specializes in generative AI integration, predictive analytics, and scalable machine learning architectures. Roshan bridges data science with business growth, ensuring robust data governance frameworks that turn unstructured enterprise data into operational competitive advantages."),
    ]
    cards = "".join(
        f'<article class="person glass reveal"><span class="avatar">{ini}</span><h3>{n}</h3>'
        f'<p class="role">{r}</p><p>{b}</p></article>'
        for ini, n, r, b in people
    )
    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Leadership Team")}
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io&nbsp;&middot;&nbsp;AI-Native Enterprise Engineering.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Executive Leadership &amp; Advisory Board.</h1>
    <p class="lede">The technology pioneers, medical directors, and enterprise governance leaders driving RisingPoint&rsquo;s global expansion across the EU, GCC, APAC, and North America.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">Executive Leadership Profiles</span>
    <h2 class="section-title reveal">Operators first. Technologists always.</h2>
    <div class="team-grid" style="margin-top:2.4rem">{cards}</div>
  </div>
</section>
{cta_band(p, "Work directly with the builders.", "No account managers between you and your architect. Request an enterprise AI audit and meet the team that ships.")}
"""


def careers_body(p):
    phases = [
        ("01", "Operational Audit &amp; Solution Architecture", "Days 1&ndash;5",
         "Process mapping, bottleneck analysis, Agent Builder tool definition, and ROI business case validation."),
        ("02", "Governance &amp; Security Accord", "Days 6&ndash;10",
         "Zero-trust boundary definition, PII redaction rules setup, AI Governance guardrail configuration, and custom MCP schema design."),
        ("03", "Production Pilot &amp; Agent Training", "Days 11&ndash;20",
         "Rapid deployment of autonomous agents into sandboxed test environments with live simulation tracking and token optimization."),
        ("04", "Full Enterprise Scale", "Days 21&ndash;30",
         "Go-live production launch, integration with core ERP/CRM/Core Banking backends, and operational team enablement."),
        ("05", "Dedicated Solutions Architect", "Ongoing Lifecycle",
         "Continuous prompt tuning, MLOps model drift tracking, continuous feature updates, and 99.9% SLA enforcement."),
    ]
    timeline = "".join(
        f'<div class="phase reveal"><span class="phase-num">{n}</span>'
        f'<div class="phase-body"><span class="dur">{dur}</span><h3>{t}</h3><p>{d}</p></div></div>'
        for n, t, dur, d in phases
    )

    code_lines = [
        '<span class="ln">1</span><span class="tk-kw">import</span> {{ AgentBuilder }} <span class="tk-kw">from</span> <span class="tk-str">"@risingpoint/core"</span>;',
        '<span class="ln">2</span>',
        '<span class="ln">3</span><span class="tk-kw">const</span> <span class="tk-var">agent</span> = <span class="tk-kw">new</span> <span class="tk-fn">AgentBuilder</span>({{',
        '<span class="ln">4</span>  tools: <span class="tk-fn">mcp</span>(<span class="tk-str">"underwriting"</span>, <span class="tk-str">"pricing"</span>, <span class="tk-str">"compliance"</span>),',
        '<span class="ln">5</span>  governance: {{ redactPII: <span class="tk-var">true</span>, proxyMs: <span class="tk-var">5</span> }},',
        '<span class="ln">6</span>  policy: {{ retention: <span class="tk-str">"zero"</span>, region: <span class="tk-str">"sovereign"</span> }},',
        '<span class="ln">7</span>}});',
        '<span class="ln">8</span>',
        '<span class="ln">9</span><span class="tk-kw">await</span> agent.<span class="tk-fn">deploy</span>({{',
        '<span class="ln">10</span>  workflow: <span class="tk-str">"policy-origination"</span>,',
        '<span class="ln">11</span>  sla: {{ uptime: <span class="tk-var">99.9</span>, latencyMs: <span class="tk-var">2000</span> }},',
        '<span class="ln">12</span>}}); <span class="tk-cm">// immutable audit trail on every tool invocation</span>',
    ]
    code_html = "<br>".join(code_lines)

    tracks = [
        ("agent-builder-runtime.ts", True),
        ("governance-proxy.py", False),
        ("fintech-settlement-engine.py", False),
        ("voice-agent-runtime.ts", False),
        ("mcp-tool-bindings.ts", False),
    ]
    side = "".join(
        f'<a href="#track" class="on">{t}</a>' if on else f'<a href="#track">{t}</a>'
        for t, on in tracks
    )

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "30-Day Deployment Model")}
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io&nbsp;&middot;&nbsp;AI-Native Enterprise Engineering.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">From discovery to live production in 30 days.</h1>
    <p class="lede">A five-phase delivery blueprint backed by dedicated solution architects, custom MCP integrations, and strict SLAs &mdash; or join the team building it.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="{CTA_HREF}">Request an Enterprise AI Audit</a>
      <a class="btn btn-ghost" href="mailto:careers@risingpoint.io?subject=Engineering%20Application">Apply &mdash; Engineering Tracks</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">The 5-Phase Delivery Blueprint</span>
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
        <div class="ide-term"><span id="ide-term-line"><span style="color:#00E699;font-weight:600">&#10154;</span> BUILD: SUCCESSFUL (100% TESTS PASSED &mdash; 99.9% SLA VERIFIED)</span><span class="caret"></span></div>
      </div>
    </div>
  </div>
</section>
{cta_band(p, "Architects wanted.", "Distributed Python/TypeScript runtime engineers, fintech settlement specialists and AI governance architects &mdash; talk to us.")}
"""


FAQ_PRODUCT = [
    ("How does RisingPoint&rsquo;s Enterprise Agent Builder differ from standard LLM wrappers?",
     "Standard wrappers simply forward prompts to public APIs. RisingPoint&rsquo;s Enterprise Agent Builder provides a full production studio with visual drag-and-drop workflow canvases, Python/TypeScript code nodes, role-based guardrails, dynamic memory state management, and 45 pre-built Model Context Protocol (MCP) tool bindings. It enables agents to execute complex, multi-step actions inside enterprise software (SAP, Salesforce, Oracle, Core Banking) with total deterministic control."),
    ("Why is RisingPoint replacing traditional BI tools like Power BI with Conversational Agentic AI?",
     "Traditional BI tools require static dashboard maintenance, rigid data models, and manual report building. RisingPoint&rsquo;s Conversational Agentic AI allows executives, operational staff, and clients to query backend data systems using plain natural language. Agents dynamically write schema-validated SQL queries, perform calculations, synthesize trend insights, and present visual summaries instantly &mdash; turning passive reports into active execution workflows."),
    ("What fintech payment frameworks and standards does RisingPoint support?",
     "RisingPoint supports end-to-end digital banking and payment engineering, including PayNet RPP certified DuitNow QR dynamic generation, ISO 8583 message handling, multi-currency account management, automated settlement split engines, and behavioral AI collections that boost loan recovery rates by 40&ndash;50%."),
    ("Is RisingPoint an implementation agency or a software platform?",
     "We are an enterprise software platform and AI infrastructure provider. We deliver production-hardened software logic and agentic ecosystems rather than lightweight experimental sandboxes or unstable wrappers."),
]

FAQ_DEPLOY = [
    ("How does RisingPoint go from discovery to live production in 30 days without breaking our existing infrastructure?",
     "We build non-disruptive middleware and API integration layers on top of your legacy systems, following a five-phase blueprint: operational audit and solution architecture (days 1&ndash;5), governance and security accord (days 6&ndash;10), production pilot and agent training (days 11&ndash;20), and full enterprise scale (days 21&ndash;30). By connecting directly to your existing SAP, Salesforce, Oracle, or Core Banking systems via secure connectors, workflows go live without a multi-year rip-and-replace project."),
    ("Can RisingPoint be deployed on private or air-gapped infrastructure?",
     "Yes. RisingPoint is cloud-agnostic and deployable across AWS, Azure, Google Cloud, regional sovereign clouds, private VPCs, and fully air-gapped on-premises data centers for organizations with strict data residency requirements."),
    ("What regions does RisingPoint currently service?",
     "RisingPoint is a global AI technology company actively delivering systems across the European Union (EU), GCC &amp; Middle East, Asia-Pacific (APAC)."),
]

FAQ_SECURITY = [
    ("How do you handle data privacy and prevent LLMs from training on our proprietary data?",
     "Zero enterprise data is ever used to train public models. We deploy zero-retention API endpoints and private, dedicated model instances where your data is encrypted at rest (AES-256) and in transit (TLS 1.3). Your proprietary data, knowledge bases, and logs remain 100% your intellectual property."),
    ("How does RisingPoint enforce AI Governance and regulatory compliance?",
     "RisingPoint integrates an Enterprise AI Governance Engine directly into its core proxy layer. It continuously monitors model performance for drift, output toxicity, and hallucination rates. It automatically redacts PII and sensitive internal data within sub-5ms latency before prompts reach any LLM. Every decision, tool execution, and prompt log is cryptographically recorded in immutable audit stores for regulatory inspection across GDPR, PDPA, PCI DSS, and local banking guidelines."),
    ("How does RisingPoint insulate clients from public model API changes?",
     "Our Multi-LLM orchestration layer decouples your enterprise business logic from public API variance, absorbing new flagship models automatically without breaking compliance or requiring code rewrites. When a model&rsquo;s accuracy drifts below threshold, calls are auto-routed to a fallback model."),
]

FAQ_COMMERCIAL = [
    ("How are ROI benchmarks set and verified before implementation?",
     "During the operational audit in days 1&ndash;5, we define clear quantitative Key Performance Indicators &mdash; reducing manual processing hours, decreasing error rates, or lifting recovery and conversion rates. Contractual milestones are mapped directly to these verified operational metrics."),
    ("What level of ongoing support and maintenance is provided post-launch?",
     "A dedicated solutions architect stays on through the ongoing lifecycle phase: continuous prompt tuning, MLOps model drift tracking, feature updates, and 99.9% SLA enforcement, backed by 24/7 monitoring of system latency, token usage, and pipeline health."),
]


def faq_body(p):
    items = []
    for q, a in FAQ_PRODUCT:
        items.append(f'<div class="faq-item" data-cat="products">{acc_item(q, a, cat="Products &amp; Platform")}</div>')
    for q, a in FAQ_DEPLOY:
        items.append(f'<div class="faq-item" data-cat="deployment">{acc_item(q, a, cat="Deployment &amp; Regions")}</div>')
    for q, a in FAQ_SECURITY:
        items.append(f'<div class="faq-item" data-cat="security">{acc_item(q, a, cat="Security &amp; Governance")}</div>')
    for q, a in FAQ_COMMERCIAL:
        items.append(f'<div class="faq-item" data-cat="commercials">{acc_item(q, a, cat="Commercials &amp; Operations")}</div>')

    return f"""
<section class="page-hero">
  <div class="container center" style="text-align:center;max-width:56rem;margin-inline:auto">
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io&nbsp;&middot;&nbsp;AI-Native Enterprise Engineering.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Enterprise FAQ &amp; Technical Knowledge Base.</h1>
    <p class="lede">Full technical, compliance, security, and operational answers &mdash; Agent Builder architecture, fintech standards, sovereign deployments, and AI Governance.</p>
    <div class="btn-row" style="justify-content:center"><a class="btn btn-ghost" href="{p}knowledge-hub.html">Browse the Knowledge Hub &amp; whitepapers</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="filter-bar">
      <button class="filter-btn active" data-filter="all">View All</button>
      <button class="filter-btn" data-filter="products">Products &amp; Platform</button>
      <button class="filter-btn" data-filter="deployment">Deployment &amp; Regions</button>
      <button class="filter-btn" data-filter="security">Security &amp; Governance</button>
      <button class="filter-btn" data-filter="commercials">Commercials &amp; Operations</button>
    </div>
    <div class="stack" style="gap:.9rem">{''.join(items)}</div>
  </div>
</section>
{cta_band(p, "Still have questions?", "Ask an engineer directly &mdash; not a sales script. Request an enterprise AI audit.")}
"""
