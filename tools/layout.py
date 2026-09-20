import json

CAPS = [
    ("intelligent-automation", "Enterprise Agent Builder", "Visual drag-and-drop canvas to production API"),
    ("bi-analytics", "Conversational Agentic AI", "Natural-language data intelligence & voice"),
    ("supply-chain-ai", "Supply Chain & Procurement AI", "Autonomous SCM agents & ledger validation"),
    ("ai-governance", "AI Governance Engine", "Drift control, PII redaction & audit trails"),
]

INDS = [
    ("fintech-insurance", "Fintech, Banking & Insurance", "Neo-banking, collections, DuitNow QR & underwriting"),
    ("automotive", "Automotive & OEM", "Dealer networks & demand analytics"),
    ("fmcg-distribution", "FMCG, Retail & Distribution", "Digital workers for inventory & routing"),
    ("travel-retail-ai", "Travel & Hospitality Retail", "Dynamic pricing & booking workers"),
]

CAR_SVG = '<svg class="car" width="10" height="10" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SHIELD_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg>'


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": "https://risingpoint.io/#organization",
        "name": "RisingPoint.io",
        "alternateName": "Rising Point Technologies",
        "url": "https://risingpoint.io/",
        "logo": "https://risingpoint.io/assets/img/logo-mark.svg",
        "slogan": "AI-Native Enterprise Infrastructure.",
        "description": "AI-Native Enterprise Infrastructure, Autonomous Agent Builders, Fintech Solutions, AI Governance Engines, Voice Systems, and Zero-Trust Workflow Orchestration.",
        "areaServed": ["European Union", "GCC", "Asia-Pacific", "North America"],
        "knowsAbout": [
            "Enterprise AI Agent Builder",
            "Conversational Agentic AI",
            "Autonomous Voice AI",
            "Fintech & Neo-Banking Platforms",
            "AI Debt Collections Engine",
            "DuitNow QR ISO 8583 Payment Gateway",
            "AI Governance & Drift Control",
            "Insurance Sales & Distribution Automation",
            "Model Context Protocol (MCP)",
        ],
        "publishingPrinciples": "https://risingpoint.io/security",
        "contactPoint": {"@type": "ContactPoint", "email": "sales-solution@risingpoint.io", "contactType": "sales"},
    }


PEOPLE_SCHEMA = [
    ("rajesh-melwani", "Rajesh Melwani", "Founder & Chief Executive Officer",
     "MIT-trained technology innovator specializing in enterprise automation, Agent Builders, and production AI Governance.",
     "Massachusetts Institute of Technology (MIT)"),
    ("dr-tanushka-mansukhani", "Dr. Tanushka Mansukhani", "Insurtech & Healthcare Strategy Director",
     "Medical leader and director guiding healthcare accounts strategy and intelligent delivery systems.", None),
    ("aparup-sengupta", "Aparup Sengupta", "Senior Advisor & Governance",
     "Serial entrepreneur, Founder & Chairman of AAJ Global Group, former Executive Chairman & Global CEO of Startek & Minacs.", None),
    ("mohit-kumar", "Mohit Kumar", "Senior Advisor & Strategic Partnerships",
     "Asia-Pacific leader across engineering, complex infrastructure, and environmental sustainability markets.", None),
    ("roshan-l", "Roshan L.", "Senior Director of AI & Data Architecture",
     "Leads RisingPoint's AI engine, MLOps, and enterprise data ecosystems across generative AI and predictive analytics.", None),
]


def people_schema():
    out = []
    for slug, name, role, desc, alma in PEOPLE_SCHEMA:
        d = {
            "@context": "https://schema.org",
            "@type": "Person",
            "@id": f"https://risingpoint.io/team#{slug}",
            "name": name,
            "jobTitle": role,
            "worksFor": {"@id": "https://risingpoint.io/#organization"},
            "description": desc,
        }
        if alma:
            d["alumniOf"] = alma
        out.append(d)
    return out


def _plain(text):
    """JSON-LD carries plain text, so unescape HTML entities and drop any markup."""
    import html as _html
    import re as _re
    return _html.unescape(_re.sub(r"<[^>]+>", "", text)).strip()


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": _plain(q),
             "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}}
            for q, a in faqs
        ],
    }


def app_schema():
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "@id": "https://risingpoint.io/#software-agent-builder",
        "name": "RisingPoint Enterprise AI Agent Builder & Governance Platform",
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Cloud-Agnostic, AWS, Azure, On-Premises, Sovereign Cloud",
        "description": "Enterprise Agent Builder, Conversational Agentic AI, sub-2s Autonomous Voice AI, full-stack Fintech engines and an AI Governance Engine with zero-trust security proxies.",
        "provider": {"@id": "https://risingpoint.io/#organization"},
        "offers": {"@type": "Offer", "priceCurrency": "USD", "availability": "https://schema.org/InStock"},
    }


def head(p, title, desc, kw, canonical_path, schemas):
    ld = "".join(
        f'\n<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in ([org_schema()] + list(schemas))
    )
    url = "https://risingpoint.io" + canonical_path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="RisingPoint.io">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{p}assets/img/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{p}assets/css/styles.css">{ld}
</head>
<body>
"""


CTA_HREF = "mailto:sales-solution@risingpoint.io?subject=Schedule%20AI%20Audit"
CTA_LABEL = "Schedule AI Audit"


def nav(p, active):
    def cap_links():
        return "".join(
            f'<a href="{p}capabilities/{slug}.html"><strong>{name}</strong><span>{sub}</span></a>'
            for slug, name, sub in CAPS
        )

    def ind_links():
        return "".join(
            f'<a href="{p}industries/{slug}.html"><strong>{name}</strong><span>{sub}</span></a>'
            for slug, name, sub in INDS
        )

    def item(key, label, href):
        cls = ' class="active"' if active == key else ""
        return f'<li{cls}><a class="nav-item" href="{href}">{label}</a></li>'

    cap_active = " active" if active == "capabilities" else ""
    ind_active = " active" if active == "industries" else ""
    return f"""
<header class="site-nav" id="site-nav">
  <div class="nav-inner">
    <a class="brand" href="{p}index.html" aria-label="RisingPoint.io home">
      <img src="{p}assets/img/logo-mark.svg" alt="" width="34" height="34">
      <span class="wordmark">Rising<em>Point</em></span>
    </a>
    <nav aria-label="Primary">
      <ul class="nav-links">
        <li class="has-dropdown{cap_active}">
          <a class="nav-item" href="{p}capabilities/intelligent-automation.html">Capabilities &amp; Products {CAR_SVG}</a>
          <div class="dropdown-menu">{cap_links()}</div>
        </li>
        <li class="has-dropdown{ind_active}">
          <a class="nav-item" href="{p}industries/fintech-insurance.html">Industries {CAR_SVG}</a>
          <div class="dropdown-menu">{ind_links()}</div>
        </li>
        {item("security", "Security &amp; Governance", p + "security.html")}
        {item("case", "Case Studies", p + "case-studies.html")}
        {item("knowledge", "Knowledge Hub", p + "knowledge-hub.html")}
        {item("team", "Leadership", p + "team.html")}
      </ul>
    </nav>
    <div class="nav-right">
      <a class="btn btn-primary nav-cta" href="{CTA_HREF}">{CTA_LABEL}</a>
      <button class="burger" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-panel" id="mobile-panel">
  <p class="m-group">Capabilities &amp; Products</p>
  {"".join(f'<a class="m-link" href="{p}capabilities/{s}.html">{n}</a>' for s, n, _ in CAPS)}
  <p class="m-group">Industries</p>
  {"".join(f'<a class="m-link" href="{p}industries/{s}.html">{n}</a>' for s, n, _ in INDS)}
  <p class="m-group">Company &amp; Knowledge</p>
  <a class="m-link" href="{p}security.html">Security &amp; AI Governance</a>
  <a class="m-link" href="{p}case-studies.html">Case Studies &amp; ROI</a>
  <a class="m-link" href="{p}knowledge-hub.html">Knowledge Hub</a>
  <a class="m-link" href="{p}faq.html">Enterprise FAQs</a>
  <a class="m-link" href="{p}team.html">Leadership Team</a>
  <a class="m-link" href="{p}careers.html">30-Day Deployment &amp; Careers</a>
  <a class="btn btn-primary" href="{CTA_HREF}">{CTA_LABEL}</a>
</div>
"""


FOOT_TELEMETRY = ["&lt; 2.0s Voice Latency", "&lt; 5ms Security Proxy",
                  "98.2% Resolution Accuracy", "99.9% Uptime SLA", "AES-256 / TLS 1.3"]

CLIENT_ROSTER = ["Liberty Insurance", "xtralife", "COACH", "PMC", "Kurnia Insurans", "Boost",
                 "Edgepoint Infrastructure", "Axiata", "Valiram Group", "MABC"]

CLIENT_LOGOS = {
    "Liberty Insurance": ("liberty.png", "Liberty Insurance"),
    "xtralife": ("xtralife.png", "xtralife"),
    "PMC": ("pmc.png", "PMC"),
    "Kurnia Insurans": ("kurnia.png", "Kurnia Insurans"),
    "Boost": ("boost.png", "Boost"),
    "Edgepoint Infrastructure": ("edgepoint.png", "Edgepoint Infrastructure"),
    "Axiata": ("axiata.png", "Axiata"),
    "Valiram Group": ("valiram.png", "Valiram Group"),
    "MABC": ("crest.png", "Australia Business Council / MABC"),
}


def cookie_banner(p):
    return f"""
<div class="cookie-banner" id="cookie-banner" role="dialog" aria-label="Cookie consent" aria-live="polite">
  <p>We use essential cookies to run this site securely. With your consent, we&rsquo;d also like to use optional analytics cookies to understand how the site is used. See our <a href="{p}privacy.html">Privacy &amp; Cookie Policy</a> for details, including how EU/EEA visitors&rsquo; rights under GDPR are handled.</p>
  <div class="cookie-actions">
    <button type="button" class="btn btn-ghost btn-sm" id="cookie-reject">Essential Only</button>
    <button type="button" class="btn btn-primary btn-sm" id="cookie-accept">Accept All</button>
  </div>
</div>
<script>
(function(){{
  var KEY = "rp_cookie_consent";
  var banner = document.getElementById("cookie-banner");
  if(!banner) return;
  function show(){{ banner.classList.add("is-visible"); }}
  function hide(){{ banner.classList.remove("is-visible"); }}
  function stored(){{ try {{ return localStorage.getItem(KEY); }} catch(e) {{ return null; }} }}
  function save(v){{ try {{ localStorage.setItem(KEY, v); }} catch(e) {{}} }}
  if(!stored()) show();
  document.getElementById("cookie-accept").addEventListener("click", function(){{ save("all"); hide(); }});
  document.getElementById("cookie-reject").addEventListener("click", function(){{ save("essential"); hide(); }});
  document.querySelectorAll('[data-cookie-settings]').forEach(function(el){{
    el.addEventListener("click", function(ev){{ ev.preventDefault(); show(); }});
  }});
}})();
</script>
"""


def footer(p):
    badge = lambda label: f'<span class="trust-badge">{SHIELD_SVG}{label}</span>'
    telemetry = "".join(f'<span class="tele-chip">{t}</span>' for t in FOOT_TELEMETRY)

    def client_markup(c):
        if c in CLIENT_LOGOS:
            fname, alt = CLIENT_LOGOS[c]
            return f'<img class="client-logo" src="{p}assets/img/clients/{fname}" alt="{alt}" loading="lazy">'
        return f'<span class="client-chip">{c}</span>'

    clients = "".join(client_markup(c) for c in CLIENT_ROSTER)
    col2 = [
        ("Neo-Banking Platform", f"{p}industries/fintech-insurance.html"),
        ("AI Debt Collections Engine", f"{p}industries/fintech-insurance.html"),
        ("Real-Time Fraud &amp; Risk AI", f"{p}industries/fintech-insurance.html"),
        ("DuitNow QR / ISO 8583 Gateway", f"{p}industries/fintech-insurance.html"),
        ("Dynamic KYC / KYB", f"{p}industries/fintech-insurance.html"),
        ("Unified CDP", f"{p}industries/fintech-insurance.html"),
    ]
    col3 = [
        ("Zero-Trust Security Proxy", f"{p}security.html"),
        ("Sovereign Cloud", f"{p}security.html"),
        ("Air-Gapped Topology", f"{p}security.html"),
        ("Model Drift Controls", f"{p}capabilities/ai-governance.html"),
        ("PII Redaction", f"{p}capabilities/ai-governance.html"),
        ("GDPR / PDPA / PCI DSS Alignment", f"{p}security.html"),
    ]
    col4 = [
        ("Leadership Team", f"{p}team.html"),
        ("30-Day Deployment Model", f"{p}careers.html"),
        ("Client Case Studies", f"{p}case-studies.html"),
        ("Knowledge Hub &amp; Documentation", f"{p}knowledge-hub.html"),
        ("Enterprise FAQs", f"{p}faq.html"),
        ("Privacy &amp; Cookie Policy", f"{p}privacy.html"),
        ("sales-solution@risingpoint.io", "mailto:sales-solution@risingpoint.io"),
    ]
    li = lambda items: "".join(f'<li><a href="{h}">{n}</a></li>' for n, h in items)
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="foot-telemetry">{telemetry}</div>
    <div class="foot-clients">
      <p class="foot-heading">Trusted by global enterprise &amp; commercial leaders</p>
      <div class="foot-client-row">{clients}</div>
    </div>
    <div class="footer-grid">
      <div class="foot-brand">
        <img src="{p}assets/img/logo-mark.svg" alt="" width="38" height="38">
        <div class="wordmark">Rising<em>Point</em></div>
        <p>RisingPoint.io — AI-Native Enterprise Infrastructure, Agent Builders, Fintech Systems, Insurance, Healthcare, Retail &amp; Autonomous Intelligence.</p>
        <p class="foot-footprint">European Union (EU) &nbsp;|&nbsp; GCC &amp; Middle East &nbsp;|&nbsp; Asia-Pacific (APAC)</p>
        <div class="cloud-chips">
          <span>AWS</span><span>Azure</span><span>GCP</span><span>Sovereign Private Cloud</span><span>Air-Gapped</span>
        </div>
      </div>
      <div>
        <p class="foot-heading">Capabilities &amp; Products</p>
        <ul class="foot-links">
          {"".join(f'<li><a href="{p}capabilities/{s}.html">{n}</a></li>' for s, n, _ in CAPS)}
          <li><a href="{p}capabilities/intelligent-automation.html">45-Action MCP Server</a></li>
          <li><a href="{p}industries/fintech-insurance.html">Fintech &amp; Banking Systems</a></li>
        </ul>
      </div>
      <div>
        <p class="foot-heading">Fintech &amp; Banking</p>
        <ul class="foot-links">{li(col2)}</ul>
      </div>
      <div>
        <p class="foot-heading">Security &amp; Governance</p>
        <ul class="foot-links">{li(col3)}</ul>
      </div>
      <div>
        <p class="foot-heading">Company &amp; Knowledge</p>
        <ul class="foot-links">{li(col4)}</ul>
      </div>
    </div>
    <div class="foot-bottom">
      <p>© 2026 RisingPoint.io. All rights reserved. &nbsp;·&nbsp; <a href="{p}privacy.html">Privacy &amp; Cookie Policy</a> &nbsp;·&nbsp; <a href="#" data-cookie-settings>Cookie Preferences</a></p>
      <div class="badge-row">
        {badge("GDPR &amp; PDPA Aligned")}
        {badge("PCI DSS &amp; SOC2 Controls")}
        {badge("AES-256 / TLS 1.3")}
      </div>
    </div>
  </div>
</footer>
{cookie_banner(p)}
<script src="{p}assets/js/main.js" defer></script>
</body>
</html>
"""


CHECK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12l5 5L20 7"/></svg>'
ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BOLT = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h6l-1 8 9-12h-6l1-8z"/></svg>'
BRAIN = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4a4 4 0 0 0-4 4v.5A3.5 3.5 0 0 0 5 12a3.5 3.5 0 0 0 3 3.46V16a4 4 0 0 0 8 0v-.54A3.5 3.5 0 0 0 19 12a3.5 3.5 0 0 0-3-3.5V8a4 4 0 0 0-4-4z"/><path d="M12 4v16"/></svg>'
CHAT = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 21l1.9-5.4A8 8 0 1 1 21 12z"/></svg>'
MIC = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 19v3"/></svg>'
DB = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg>'
LOCK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>'
ROUTE = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h7a4 4 0 0 0 0-8H9a4 4 0 0 1 0-8h7"/></svg>'


def cta_band(p, title="Put AI into production.", body="Talk directly with the engineers who will architect your deployment. Defined ROI benchmarks. 99.9% uptime SLA. Live in 30 days."):
    return f"""
<section class="section-tight">
  <div class="container">
    <div class="glass cta-band reveal">
      <h2>{title}</h2>
      <p>{body}</p>
      <div class="btn-row">
        <a class="btn btn-primary btn-lg" href="{CTA_HREF}">Request an Enterprise AI Audit</a>
        <a class="btn btn-ghost btn-lg" href="{p}case-studies.html">View Case Studies &amp; ROI</a>
      </div>
    </div>
  </div>
</section>
"""


def acc_item(q, a, cat=None, extra_class=""):
    tag = f'<span class="cat-tag">{cat}</span>' if cat else ""
    cls = f" {extra_class}" if extra_class else ""
    return f'<details class="acc{cls}"><summary>{q}</summary><div class="acc-body">{tag}{a}</div></details>'


def metric_card(value_html, label, sub, count_attrs="", delay=""):
    d = f' style="--d:{delay}"' if delay else ""
    # Long, non-numeric values (e.g. "AES-256 / TLS 1.3") need a smaller type scale
    # than the count-up figures, or they overflow the card.
    cls = "metric-value is-text" if not count_attrs and len(value_html) > 6 else "metric-value"
    return f'''<div class="metric-card glass reveal"{d}>
  <div class="{cls}" {count_attrs}>{value_html}</div>
  <div class="metric-label">{label}</div>
  <div class="metric-sub">{sub}</div>
</div>'''


def crumb(section, current):
    return f'<div class="crumb"><span>{section}</span><span>/</span><b>{current}</b></div>'
