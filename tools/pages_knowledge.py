from layout import cta_band, crumb, acc_item, CTA_HREF

PAPERS = [
    ("Whitepaper 01", "Architecting Zero-Trust AI Proxies for Sub-5ms Security Enforcements in Financial Services",
     "How edge proxies perform PII redaction, prompt-injection defense and toxicity filtering inside a five-millisecond budget without adding perceptible end-user latency.",
     "security.html"),
    ("Whitepaper 02", "Eliminating Power BI: How Conversational Agentic AI Replaces Legacy Dashboards with Real-Time Database Orchestration",
     "Schema-validated SQL generation, role-based masking at query time, and the migration path from static dashboard estates to natural-language execution workflows.",
     "capabilities/bi-analytics.html"),
    ("Whitepaper 03", "Building Production-Grade Multi-Agent Networks with Model Context Protocol (MCP) and Python/TypeScript Canvas",
     "Tool binding, sub-agent delegation across verification, pricing, underwriting and compliance roles, and regression testing before deployment.",
     "capabilities/intelligent-automation.html"),
    ("Whitepaper 04", "AI Governance in Modern Insurance: Automated Model Drift Detection, PII Masking, and Immutable Audit Trails",
     "Continuous drift and bias monitoring, fallback model routing, and append-only cryptographic audit stores built for insurance regulator inspection.",
     "capabilities/ai-governance.html"),
]

FAQS = [
    ("Q1 &middot; How does RisingPoint&rsquo;s Enterprise Agent Builder differ from standard LLM wrappers?",
     "Standard wrappers simply forward prompts to public APIs. RisingPoint&rsquo;s Enterprise Agent Builder provides a full production studio with visual drag-and-drop workflow canvases, Python/TypeScript code nodes, role-based guardrails, dynamic memory state management, and 45 pre-built Model Context Protocol (MCP) tool bindings. It enables agents to execute complex, multi-step actions inside enterprise software (SAP, Salesforce, Oracle, Core Banking) with total deterministic control."),
    ("Q2 &middot; Why is RisingPoint replacing traditional BI tools like Power BI with Conversational Agentic AI?",
     "Traditional BI tools require static dashboard maintenance, rigid data models, and manual report building. RisingPoint&rsquo;s Conversational Agentic AI allows executives, operational staff, and clients to query backend data systems using plain natural language. Agents dynamically write schema-validated SQL queries, perform calculations, synthesize trend insights, and present visual summaries instantly &mdash; turning passive reports into active execution workflows."),
    ("Q3 &middot; How does RisingPoint enforce AI Governance and regulatory compliance?",
     "RisingPoint integrates an Enterprise AI Governance Engine directly into its core proxy layer. It continuously monitors model performance for drift, output toxicity, and hallucination rates. It automatically redacts PII and sensitive internal data within sub-5ms latency before prompts reach any LLM. Every decision, tool execution, and prompt log is cryptographically recorded in immutable audit stores for regulatory inspection across GDPR, PDPA, PCI DSS, and local banking guidelines."),
    ("Q4 &middot; What fintech payment frameworks and standards does RisingPoint support?",
     "RisingPoint supports end-to-end digital banking and payment engineering, including PayNet RPP certified DuitNow QR dynamic generation, ISO 8583 message handling, multi-currency account management, automated settlement split engines, and behavioral AI collections that boost loan recovery rates by 40&ndash;50%."),
    ("Q5 &middot; Can RisingPoint be deployed on private or air-gapped infrastructure?",
     "Yes. RisingPoint is cloud-agnostic and deployable across AWS, Azure, Google Cloud, regional sovereign clouds, private VPCs, and fully air-gapped on-premises data centers for organizations with strict data residency requirements."),
    ("Q6 &middot; What regions does RisingPoint currently service?",
     "RisingPoint is a global AI technology company actively delivering systems across the European Union (EU), GCC &amp; Middle East, Asia-Pacific (APAC), and expanding operations into North America."),
]


def knowledge_body(p):
    papers = "".join(
        f'<a class="paper-card glass reveal" href="{p}{href}"><span class="idx">{idx}</span>'
        f'<h3>{title}</h3><p style="color:var(--muted);font-size:.85rem;margin-top:.7rem">{desc}</p>'
        f'<span class="card-link">Read the architecture</span></a>'
        for idx, title, desc, href in PAPERS
    )
    faqs = "".join(acc_item(q, a) for q, a in FAQS)

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Knowledge Hub")}
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io&nbsp;&middot;&nbsp;AI-Native Enterprise Engineering.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Knowledge Hub, Documentation &amp; Technical FAQs.</h1>
    <p class="lede">Technical whitepapers, AI architectural frameworks, and enterprise answers for Agent Builders, Fintech infrastructure, and AI Governance.</p>
    <div class="btn-row"><a class="btn btn-primary" href="{CTA_HREF}">Request an Enterprise AI Audit</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <span class="eyebrow">Knowledge Hub Articles &amp; Architecture Specs</span>
    <h2 class="section-title reveal">Architecture notes from production deployments.</h2>
    <div class="spec-grid">{papers}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Frequently Asked Questions</span>
    <h2 class="section-title reveal">The six questions every enterprise buyer opens with.</h2>
    <div class="acc-set" style="margin-top:2.2rem">{faqs}</div>
    <div class="btn-row" style="margin-top:2rem">
      <a class="btn btn-ghost" href="{p}faq.html">Browse the full technical FAQ &amp; knowledge base</a>
    </div>
  </div>
</section>
{cta_band(p, "Ask an engineer, not a sales script.", "Bring your architecture, your regulator and your latency budget. We will map the deployment in a single technical session.")}
"""
