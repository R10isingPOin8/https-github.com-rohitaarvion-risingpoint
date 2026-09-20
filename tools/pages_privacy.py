from layout import cta_band, crumb, acc_item, CTA_HREF
from layout import LOCK, SHIELD_SVG, DB, CHECK

COOKIE_TYPES = [
    ("Essential Cookies", "Always active",
     "Required for core functionality &mdash; secure page navigation, load balancing, and remembering your cookie preference itself. The site cannot function correctly without these, so they cannot be switched off."),
    ("Analytics Cookies", "Optional &mdash; on with &ldquo;Accept All&rdquo;",
     "Help us understand aggregate visitor behaviour (e.g. which pages are viewed, session length) so we can improve the site. No data collected here is sold to third parties."),
    ("Preference Cookies", "Optional &mdash; on with &ldquo;Accept All&rdquo;",
     "Remember choices you make on the site (such as filter selections) so you don&rsquo;t have to re-select them on every visit."),
]

FAQS = [
    ("How do I change my cookie choice after my first visit?",
     "Click &ldquo;Cookie Preferences&rdquo; in the footer of any page at any time. This reopens the consent banner so you can switch between &ldquo;Accept All&rdquo; and &ldquo;Essential Only&rdquo;."),
    ("Do you use cookies to track me across other websites?",
     "No. Cookies set on this site are used only to operate risingpoint.io and to understand usage of this site. We do not use third-party advertising or cross-site tracking cookies."),
    ("What rights do EU/EEA visitors have under GDPR?",
     "Under the General Data Protection Regulation, EU/EEA visitors have the right to access, correct, delete, or export personal data we hold about them, and the right to withdraw cookie consent at any time. See the Data Controller section below for how to exercise these rights."),
]


def privacy_body(p):
    cookie_rows = "".join(
        f"<tr><td>{name}</td><td style='color:var(--emerald)'>{status}</td><td>{desc}</td></tr>"
        for name, status, desc in COOKIE_TYPES
    )
    faqs = "".join(acc_item(q, a) for q, a in FAQS)

    return f"""
<section class="page-hero">
  <div class="container">
    {crumb("Company", "Privacy &amp; Cookie Policy")}
    <span class="kicker reveal in-view"><span class="dot"></span>RisingPoint.io &middot; Trust &amp; Compliance.</span>
    <h1 class="display" style="margin-top:1.3rem;font-size:clamp(2.2rem,4.2vw,3.4rem)">Privacy, cookies &amp; your GDPR rights.</h1>
    <p class="lede">This page explains what cookies risingpoint.io uses, why we use them, and the choices available to visitors from the EU/EEA and elsewhere under GDPR and equivalent regional frameworks (PDPA, CCPA).</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Cookie Categories</span>
    <h2 class="section-title reveal">What each cookie type does.</h2>
    <div class="table-wrap reveal" style="margin-top:2rem">
      <table class="data-table">
        <thead><tr><th>Category</th><th>Default state</th><th>Purpose</th></tr></thead>
        <tbody>{cookie_rows}</tbody>
      </table>
    </div>
    <div class="btn-row">
      <a class="btn btn-ghost" href="#" data-cookie-settings>Open Cookie Preferences</a>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Data Controller &amp; Contact Details</span>
    <h2 class="section-title reveal">Who is responsible for your data.</h2>
    <div class="panel glass reveal" style="margin-top:1.6rem">
      <p class="lede">
        <b style="color:#fff">Primary Data Controller:</b> Rising Point LLC (United Arab Emirates)<br>
        <b style="color:#fff">Regional Operating Entity (APAC):</b> RisingPoint Technologies SB (Malaysia)<br>
        <b style="color:#fff">Global Privacy / DPO Contact:</b> <a href="mailto:sales-solution@risingpoint.io" style="color:var(--emerald)">sales-solution@risingpoint.io</a>
      </p>
      <p class="lede" style="margin-top:1.2rem">This Privacy Policy applies to personal data processed by <b style="color:#fff">Rising Point LLC</b> (United Arab Emirates) and its regional operating entity, <b style="color:#fff">RisingPoint Technologies SB</b> (Malaysia) (collectively &ldquo;RisingPoint.io,&rdquo; &ldquo;we,&rdquo; &ldquo;us,&rdquo; or &ldquo;our&rdquo;), both operating under RisingPoint.io. Depending on your geographic location or commercial agreement, your primary contracting entity and data controller is either Rising Point LLC or RisingPoint Technologies SB. Both entities adhere to this unified global privacy framework.</p>

      <h3 style="margin-top:2rem;color:#fff;font-size:1.05rem">Information Collected and Processed</h3>
      <p class="lede">We process personal data provided directly by you, generated through platform usage, or configured within our solutions: identity &amp; account details (name, professional email, organization, job title, administrative credentials); system &amp; telemetry data (diagnostic logs, IP addresses, session metadata, performance metrics, security audit trails); and operational query data (prompts, workflows, inputs, and operational metadata processed through our platform).</p>

      <h3 style="margin-top:2rem;color:#fff;font-size:1.05rem">Data Hosting, Sovereign Clouds &amp; Third Parties</h3>
      <p class="lede">Customer data is hosted and processed on dedicated cloud providers and regional sovereign cloud partners chosen to align with local data residency requirements across APAC, the GCC, and international markets. To deliver advanced AI capabilities, we interface with vetted third parties and LLM principals; data transmitted to external model engines is sanitized or tokenized where feasible. Technical and contractual controls with our cloud providers, sovereign partners, and LLM principals ensure customer inputs are not repurposed to train public foundational models without authorization.</p>

      <h3 style="margin-top:2rem;color:#fff;font-size:1.05rem">Legal Grounds for Processing</h3>
      <p class="lede">Processing is conducted under contractual necessity (to provision platform services and maintain client accounts via Rising Point LLC or RisingPoint Technologies SB), legitimate interests (to operate, secure, and optimize our infrastructure and platform integrity), and legal &amp; regulatory compliance (corporate reporting, tax regulations, and statutory disclosures).</p>

      <h3 style="margin-top:2rem;color:#fff;font-size:1.05rem">Global Cross-Border Data Transfers</h3>
      <p class="lede">Because Rising Point operates globally, data may be hosted or processed across secured nodes operated by us, our regional entities, cloud providers, sovereign cloud partners, or third parties across Malaysia, the UAE, APAC, the EU, the US, and regional data centers. Transfers are governed by industry-standard contractual safeguards, Standard Contractual Clauses (SCCs), and end-to-end encryption in transit and at rest.</p>

      <h3 style="margin-top:2rem;color:#fff;font-size:1.05rem">Statutory Privacy Rights by Region</h3>
      <p class="lede">
        <b style="color:#fff">Malaysia (PDPA 2010):</b> Right to access, update, or correct personal data held by RisingPoint Technologies SB, and to withdraw processing consent.<br>
        <b style="color:#fff">GCC &amp; UAE (Decree-Law No. 45/2021):</b> Rights to access, request transfer, correct, erase, or restrict processing.<br>
        <b style="color:#fff">EU/UK (GDPR):</b> Access, correction, deletion, restriction, portability, and objection rights.<br>
        <b style="color:#fff">Americas (CCPA/CPRA):</b> Rights to know, access, correct, and request deletion. We do not sell personal data.<br>
        <b style="color:#fff">Singapore, Australia &amp; New Zealand:</b> Rights to request access, correct data, and manage consent under applicable local privacy acts.
      </p>
      <p class="lede" style="margin-top:1rem">To submit a privacy request from any region, contact <a href="mailto:sales-solution@risingpoint.io" style="color:var(--emerald)">sales-solution@risingpoint.io</a>.</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Corporate Identity</span>
    <h2 class="section-title reveal">Corporate identity &amp; non-affiliation.</h2>
    <div class="panel glass reveal" style="margin-top:1.6rem">
      <p class="lede">RisingPoint.io is exclusively owned and operated by <b style="color:#fff">Rising Point LLC</b> (United Arab Emirates) and its regional operating entity, <b style="color:#fff">RisingPoint Technologies SB</b> (Malaysia) (collectively &ldquo;Rising Point&rdquo;).</p>
      <p class="lede" style="margin-top:1rem">Rising Point is an independent corporate entity. Rising Point LLC and RisingPoint Technologies SB have no association, affiliation, sponsorship, endorsement, joint venture, or contractual relationship with any other corporate entities, companies, or organizations operating under similar or identical names in any other jurisdiction worldwide. Any reference to services, products, or websites outside of official RisingPoint.io domains does not represent Rising Point LLC or RisingPoint Technologies SB.</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <span class="eyebrow">Privacy FAQ</span>
    <h2 class="section-title reveal">Common questions from visitors &amp; regulators.</h2>
    <div class="acc-set" style="margin-top:2.2rem">{faqs}</div>
  </div>
</section>
{cta_band(p, "Governance-first, by design.", "Read more about our Zero-Trust Security architecture and regulatory alignment across GDPR, PDPA, PCI DSS and SOC2.")}
"""
