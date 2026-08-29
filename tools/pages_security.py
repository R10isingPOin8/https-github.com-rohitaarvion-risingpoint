from layout import cta_band, crumb, acc_item, metric_card, CTA_HREF
from layout import LOCK, SHIELD_SVG, BRAIN, CHECK, DB

MATRIX = [
    ("Data Encryption at Rest", "AES-256 Cryptographic Standard",
     "Secures vector stores, memory states, prompt logs, and database pipelines."),
    ("Data Encryption in Transit", "TLS 1.3 Mandatory Tunneling",
     "Encrypts voice streams, API webhooks, and real-time chat sockets."),
    ("Edge Security Proxy Latency", "Sub-5 Milliseconds (&lt; 5ms)",
     "Performs real-time PII redaction, prompt injection defense, and toxicity filtering."),
    ("AI Governance &amp; Drift Control", "Continuous Model Monitoring",
     "Auto-detects model accuracy drift, hallucination rates, and enforces fallback routing."),
    ("Regulatory Compliance Controls", "GDPR, PDPA, PCI DSS, SOC2 Aligned",
     "Built-in controls for regional data privacy laws across EU, GCC, APAC, and US."),
    ("Deployment Topologies", "Managed Cloud, Sovereign, Air-Gapped",
     "Supports fully isolated, private VPC, and on-premises deployments."),
]

TOPOLOGIES = [
    ("Managed Cloud", "AWS, Azure and Google Cloud regions with dedicated tenancy, zero-retention model endpoints and customer-managed keys."),
    ("Sovereign Cloud", "In-country regional sovereign clouds for jurisdictions with strict data residency mandates across the EU, GCC and APAC."),
    ("Private VPC", "Deployed inside your own cloud account. Inference, vector stores and audit ledgers never leave your network perimeter."),
    ("Air-Gapped On-Premises", "Fully isolated data-centre topology with no outbound internet path, for defence-grade and central-banking environments."),
]

FAQS = [
    ("Can RisingPoint be deployed on private or air-gapped infrastructure?",
     "Yes. RisingPoint is cloud-agnostic and deployable across AWS, Azure, Google Cloud, regional sovereign clouds, private VPCs, and fully air-gapped on-premises data centers for organizations with strict data residency requirements."),
    ("How do you prevent LLMs from training on our proprietary data?",
     "Zero enterprise data is ever used to train public models. We deploy zero-retention API endpoints and private, dedicated model instances where your data is encrypted at rest (AES-256) and in transit (TLS 1.3). Your proprietary data, knowledge bases, and logs remain 100% your intellectual property."),
    ("What exactly does the sub-5ms security proxy do?",
     "Every inbound prompt and outbound completion passes through an edge proxy that strips personally identifiable information, payment data and confidential enterprise IP, defends against prompt injection, and applies toxicity filtering &mdash; all inside a sub-5ms budget so end-user latency is unaffected."),
]


def security_body(p):
    rows = "".join(
        f"<tr><td>{layer}</td><td>{spec}</td><td style='color:var(--emerald)'>{out}</td></tr>"
        for layer, spec, out in MATRIX
    )
    topo = "".join(
        f'<article class="cap-card glass reveal"><span class="icn">{LOCK}</span><h3>{t}</h3><p>{d}</p></article>'
        for t, d in TOPOLOGIES
    )
    faqs = "".join(acc_item(q, a) for q, a in FAQS)

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Platform", "Security &amp; AI Governance")}
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io&nbsp;&middot;&nbsp;AI-Native Enterprise Engineering.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Zero-Trust Security &amp; AI Governance Architecture.</h1>
    <p class="lede">Cryptographic encryption (AES-256 / TLS 1.3), sub-5ms security proxies, strict PII redaction, and global data sovereignty compliance across GDPR, PDPA and PCI DSS.</p>
    <div class="btn-row"><a class="btn btn-primary" href="{CTA_HREF}">Request an Enterprise AI Audit</a></div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="metrics-grid">
      {metric_card("&lt;", "Edge Security Proxy Latency", "PII redaction &amp; injection defense per request", 'data-count="5" data-prefix="&lt;" data-suffix="ms"')}
      {metric_card("AES-256", "Encryption at Rest", "Vector stores, memory states &amp; prompt logs", "", "80ms")}
      {metric_card("TLS 1.3", "Encryption in Transit", "Voice streams, webhooks &amp; chat sockets", "", "160ms")}
      {metric_card("", "Platform SLA Uptime Availability", "Managed, sovereign &amp; air-gapped estates", 'data-count="99.9" data-suffix="%"', "240ms")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Comprehensive Security &amp; Governance Matrix</span>
    <h2 class="section-title reveal">Every control, with its operational outcome.</h2>
    <div class="table-wrap reveal" style="margin-top:2rem">
      <table class="data-table">
        <thead><tr><th>Security &amp; Governance Layer</th><th>Technical Baseline Specification</th><th>Enterprise Operational Outcome</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <div class="stat-line" style="margin-top:1.6rem">
      <span class="stat-pill v">GDPR</span><span class="stat-pill v">PDPA</span><span class="stat-pill b">PCI DSS</span>
      <span class="stat-pill b">SOC2</span><span class="stat-pill">Financial &amp; Insurance Regulator Guidelines</span>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Deployment Topologies</span>
    <h2 class="section-title reveal">Run it where your regulator requires.</h2>
    <div class="cards-grid" style="margin-top:2.4rem">{topo}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="two-col">
      <div class="reveal">
        <span class="eyebrow">Governance Engine</span>
        <h2 class="section-sub">Continuous model monitoring, guardrails &amp; auditability.</h2>
        <p class="lede">The AI Governance Engine sits inside the core proxy layer. It tracks model drift, output entropy, and response accuracy across multi-LLM deployments, auto-routing calls to fallback models when performance thresholds dip.</p>
        <p class="lede" style="margin-top:.9rem">Every prompt, agent reasoning path, tool invocation, and decision output is logged in append-only cryptographic databases for regulatory reporting.</p>
        <div class="btn-row"><a class="btn btn-ghost" href="{p}capabilities/ai-governance.html">Inspect the Governance Engine</a></div>
      </div>
      <div class="panel glass reveal" style="--d:120ms">
        <span class="panel-label">Request Path &mdash; Zero-Trust Proxy</span>
        <ul class="agent-log">
          <li><span class="t">t+0.0ms</span>inbound prompt received &middot; tenant=eu-west-sovereign</li>
          <li><span class="t">t+1.2ms</span>PII scan &rarr; <span class="ok">4 entities redacted</span> (name, IBAN, phone, DOB)</li>
          <li><span class="t">t+2.4ms</span>prompt-injection classifier &rarr; clean</li>
          <li><span class="t">t+3.6ms</span>policy check &rarr; model allow-list enforced</li>
          <li><span class="t">t+4.7ms</span><span class="badge-ok">4.7ms</span> forwarded to model router</li>
          <li><span class="t">t+0.9s</span>completion returned &middot; toxicity filter pass &middot; audit hash written</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Security FAQ</span>
    <h2 class="section-title reveal">What compliance teams ask first.</h2>
    <div class="acc-set" style="margin-top:2.2rem">{faqs}</div>
  </div>
</section>
{cta_band(p, "Governance is the runtime, not a report.", "Deploy autonomous agents whose every action is redacted, scored, logged and replayable for any regulator &mdash; by design.")}
"""
