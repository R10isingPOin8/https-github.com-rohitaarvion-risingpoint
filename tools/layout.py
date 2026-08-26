import json

CAPS = [
    ("intelligent-automation", "Intelligent Process Automation", "AI workflow engines & SOP execution"),
    ("bi-analytics", "BI & Analytics", "Data lakehouses & real-time dashboards"),
    ("supply-chain-ai", "Supply Chain AI", "Autonomous SCM agents & forecasting"),
    ("ai-governance", "AI Governance & Safety", "Audit-ready, explainable automations"),
]

INDS = [
    ("energy", "Energy & Utilities", "Upstream analytics & HSE voice reporting"),
    ("automotive", "Automotive & OEM", "Dealer networks & demand analytics"),
    ("fmcg-distribution", "FMCG, Retail & Distribution", "Digital workers for inventory & routing"),
    ("fintech-insurance", "Financial Services & Insurance", "Payment middleware & collections bots"),
    ("travel-retail-ai", "Travel & Hospitality Retail", "Dynamic pricing & booking workers"),
]

CAR_SVG = '<svg class="car" width="10" height="10" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SHIELD_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg>'


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "RisingPoint.io",
        "url": "https://risingpoint.io/",
        "logo": "https://risingpoint.io/assets/img/logo-mark.svg",
        "slogan": "AI that works in Production.",
        "description": "RisingPoint.io engineers production-grade enterprise Intelligent Process Automation, AI workflow engines, voice and chat agents, and data lakehouses. Live in days with guaranteed ROI benchmarks.",
        "contactPoint": {"@type": "ContactPoint", "email": "hello@risingpoint.io", "contactType": "sales"},
    }


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }


def app_schema():
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "RisingPoint Enterprise AI Platform",
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Web, AWS, Azure, GCP, Sovereign Private Cloud",
        "description": "Production-grade enterprise AI platform: intelligent process automation, autonomous voice agents, multi-LLM orchestration and distributed data lakehouses.",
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
          <a class="nav-item" href="{p}capabilities/intelligent-automation.html">Capabilities {CAR_SVG}</a>
          <div class="dropdown-menu">{cap_links()}</div>
        </li>
        <li class="has-dropdown{ind_active}">
          <a class="nav-item" href="{p}industries/energy.html">Industries {CAR_SVG}</a>
          <div class="dropdown-menu">{ind_links()}</div>
        </li>
        {item("case", "Case Studies", p + "case-studies.html")}
        {item("faq", "FAQ", p + "faq.html")}
        {item("team", "Team", p + "team.html")}
        {item("careers", "Careers", p + "careers.html")}
      </ul>
    </nav>
    <div class="nav-right">
      <a class="btn btn-primary nav-cta" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a>
      <button class="burger" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-panel" id="mobile-panel">
  <p class="m-group">Capabilities</p>
  {"".join(f'<a class="m-link" href="{p}capabilities/{s}.html">{n}</a>' for s, n, _ in CAPS)}
  <p class="m-group">Industries</p>
  {"".join(f'<a class="m-link" href="{p}industries/{s}.html">{n}</a>' for s, n, _ in INDS)}
  <p class="m-group">Company</p>
  <a class="m-link" href="{p}case-studies.html">Case Studies</a>
  <a class="m-link" href="{p}faq.html">FAQ</a>
  <a class="m-link" href="{p}team.html">Team</a>
  <a class="m-link" href="{p}careers.html">Careers</a>
  <a class="btn btn-primary" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a>
</div>
"""


def footer(p):
    badge = lambda label: f'<span class="trust-badge">{SHIELD_SVG}{label}</span>'
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="foot-brand">
        <img src="{p}assets/img/logo-mark.svg" alt="" width="38" height="38">
        <div class="wordmark">Rising<em>Point</em></div>
        <p>Production-grade enterprise AI. Full-stack automation, autonomous voice agents and distributed data lakehouses — engineered into your stack.</p>
        <div class="cloud-chips">
          <span>AWS</span><span>Azure</span><span>GCP</span><span>Sovereign Private Cloud</span>
        </div>
      </div>
      <div>
        <p class="foot-heading">Capabilities</p>
        <ul class="foot-links">
          {"".join(f'<li><a href="{p}capabilities/{s}.html">{n}</a></li>' for s, n, _ in CAPS)}
        </ul>
      </div>
      <div>
        <p class="foot-heading">Industries</p>
        <ul class="foot-links">
          {"".join(f'<li><a href="{p}industries/{s}.html">{n}</a></li>' for s, n, _ in INDS)}
        </ul>
      </div>
      <div>
        <p class="foot-heading">Company</p>
        <ul class="foot-links">
          <li><a href="{p}case-studies.html">Case Studies</a></li>
          <li><a href="{p}faq.html">FAQ</a></li>
          <li><a href="{p}team.html">Team</a></li>
          <li><a href="{p}careers.html">Careers</a></li>
          <li><a href="mailto:hello@risingpoint.io">hello@risingpoint.io</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <p>© 2026 RisingPoint.io — All rights reserved.</p>
      <div class="badge-row">
        {badge("GDPR Compliant")}
        {badge("PCI-DSS Certified")}
        {badge("GoodFirms Certified · Top AI Company")}
      </div>
    </div>
  </div>
</footer>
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


def cta_band(p, title="Put AI into production.", body="Talk directly with the engineers who will architect your deployment. Defined ROI benchmarks. 99.9% uptime SLA. Live in 90 days."):
    return f"""
<section class="section-tight">
  <div class="container">
    <div class="glass cta-band reveal">
      <h2>{title}</h2>
      <p>{body}</p>
      <div class="btn-row">
        <a class="btn btn-primary btn-lg" href="mailto:hello@risingpoint.io?subject=Schedule%20Technical%20Briefing">Schedule Technical Briefing</a>
        <a class="btn btn-ghost btn-lg" href="{p}case-studies.html">View Live Case Studies</a>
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
    return f'''<div class="metric-card glass reveal"{d}>
  <div class="metric-value" {count_attrs}>{value_html}</div>
  <div class="metric-label">{label}</div>
  <div class="metric-sub">{sub}</div>
</div>'''


def crumb(section, current):
    return f'<div class="crumb"><span>{section}</span><span>/</span><b>{current}</b></div>'
