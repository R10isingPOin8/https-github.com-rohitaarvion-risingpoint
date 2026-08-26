import os

from layout import head, nav, footer
import pages_home
import pages_capabilities as caps
import pages_industries as inds
import pages_company as co

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FAQ_HOME = [
    ("How does RisingPoint achieve a “Live in 90 Days” deployment timeline without breaking our existing infrastructure?",
     "We build non-disruptive middleware and API integration layers on top of your legacy systems. By connecting directly to your existing SAP, Salesforce, Oracle, or custom databases via secure connectors, we run parallel automated workflows that go live without requiring a multi-year rip-and-replace project."),
    ("How do you handle data privacy and prevent LLMs from training on our proprietary data?",
     "Zero enterprise data is ever used to train public models. We deploy zero-retention API endpoints and private, dedicated model instances where your data is encrypted at rest (AES-256) and in transit (TLS 1.3). Your proprietary data, knowledge bases, and logs remain 100% your intellectual property."),
    ("How are ROI benchmarks set and verified before implementation?",
     "During our initial technical scoping phase, we define clear quantitative Key Performance Indicators (KPIs)—such as reducing manual processing hours, decreasing error rates, or lowering fleet logistics expenses. Contractual milestones are mapped directly to these verified operational metrics."),
]

PAGES = [
    dict(
        out="index.html", depth=0, active="home",
        title="Enterprise AI Architecture & Platform Engineering | RisingPoint.io",
        desc="RisingPoint.io engineers production-grade enterprise Intelligent Process Automation & AI Workflow Engines, voice – chat agents, and data lakehouses. Live in days with guaranteed ROI benchmarks.",
        kw="Enterprise AI Architecture, AI Platform Engineering, Production AI Automation, RisingPoint.io",
        canonical="/",
        schemas=[{"app": True}, {"faq": FAQ_HOME}],
        body=pages_home.body,
    ),
    dict(
        out="capabilities/intelligent-automation.html", depth=1, active="capabilities",
        title="Intelligent Process Automation & AI Workflow Engines | RisingPoint.io",
        desc="Eliminate manual SOP bottlenecks. RisingPoint translates static business logs and workflows into live, 24/7 AI automation engines integrated with SAP & Salesforce.",
        kw="Intelligent Process Automation, Enterprise AI Workflows, SOP Automation, OmniAI CRM Middleware",
        canonical="/capabilities/intelligent-automation",
        schemas=[],
        body=caps.auto_body,
    ),
    dict(
        out="capabilities/bi-analytics.html", depth=1, active="capabilities",
        title="Enterprise Data Lakehouse & Real-Time BI Platforms | RisingPoint.io",
        desc="Unify global operational data with RisingPoint's multi-tier Data Lakehouse architectures, Power BI dashboards, and natural-language SQL assistants.",
        kw="Enterprise Data Lakehouse, Conversational Analytics, Real-Time BI Dashboards, Power BI Integration",
        canonical="/capabilities/bi-analytics",
        schemas=[],
        body=caps.bi_body,
    ),
    dict(
        out="capabilities/supply-chain-ai.html", depth=1, active="capabilities",
        title="Supply Chain AI Platform & Autonomous SCM Agents | RisingPoint.io",
        desc="Optimize SCM operations with RisingPoint's two-layer AI architecture. Predictive demand forecasting coupled with autonomous digital workers and procurement validation.",
        kw="Supply Chain AI, Autonomous Digital Workers, Demand Forecasting Engine, Procurement Ledger Validation",
        canonical="/capabilities/supply-chain-ai",
        schemas=[],
        body=caps.scm_body,
    ),
    dict(
        out="capabilities/ai-governance.html", depth=1, active="capabilities",
        title="Explainable AI Governance & Enterprise Compliance | RisingPoint.io",
        desc="Audit-ready enterprise AI. RisingPoint embeds human-readable justification logs, drift monitoring, zero-trust security, and Multi-LLM decoupling.",
        kw="Explainable AI Governance, Audit-Ready AI, MLOps Drift Monitoring, Sovereign Cloud AI",
        canonical="/capabilities/ai-governance",
        schemas=[],
        body=caps.gov_body,
    ),
    dict(
        out="industries/energy.html", depth=1, active="industries",
        title="Enterprise AI Solutions for Energy & Utilities | RisingPoint.io",
        desc="Production AI for global energy networks. Upstream asset analytics, multilingual HSE voice incident reporting, and fuel intake logistics.",
        kw="Energy AI Solutions, Upstream Asset Analytics, HSE Voice Reporting, Fuel Intake Logistics",
        canonical="/industries/energy",
        schemas=[],
        body=inds.energy_body,
    ),
    dict(
        out="industries/automotive.html", depth=1, active="industries",
        title="Enterprise AI Platforms for Automotive OEMs | RisingPoint.io",
        desc="Modernize OEM operations and dealer networks. Non-disruptive AI layers bridging mainframes with dynamic demand analytics.",
        kw="Automotive AI Platform, OEM Supply Chain Optimization, Dealer Management System AI",
        canonical="/industries/automotive",
        schemas=[],
        body=inds.auto_body,
    ),
    dict(
        out="industries/fmcg-distribution.html", depth=1, active="industries",
        title="AI Platform for FMCG Distribution & Demand Forecasting | RisingPoint.io",
        desc="Eliminate overstock liabilities and automate distribution. Deploys 5 managed digital workers across FMCG inventory, routing, and invoicing.",
        kw="FMCG AI Automation, Retail Demand Forecasting, Dynamic Route Optimization, Cold Chain AI",
        canonical="/industries/fmcg-distribution",
        schemas=[],
        body=inds.fmcg_body,
    ),
    dict(
        out="industries/fintech-insurance.html", depth=1, active="industries",
        title="High-Performance Fintech Middleware & Financial AI | RisingPoint.io",
        desc="Deploy production-grade core payment middleware, automated underwriting, AI collections bots, and sub-second anti-fraud transaction switching.",
        kw="Fintech Middleware, Automated Underwriting AI, Sub-Second Fraud Detection, AI Collections Bot",
        canonical="/industries/fintech-insurance",
        schemas=[],
        body=inds.fintech_body,
    ),
    dict(
        out="industries/travel-retail-ai.html", depth=1, active="industries",
        title="Travel AI Automation & Omni-Channel Retail Platforms | RisingPoint.io",
        desc="High-throughput AI for travel networks and retail brands. Dynamic pricing elasticity, automated booking workers, and hyper-personalization.",
        kw="Travel AI Engine, Dynamic Pricing Elasticity, Automated Reservation Agent, Omni-Channel Retail AI",
        canonical="/industries/travel-retail-ai",
        schemas=[],
        body=inds.travel_body,
    ),
    dict(
        out="case-studies.html", depth=0, active="case",
        title="Enterprise AI Case Studies & Proven Operational ROI | RisingPoint.io",
        desc="Real-world data platform implementations and measurable ROI tracking. See how RisingPoint delivers validated corporate cost reductions.",
        kw="Enterprise AI Case Studies, AI ROI Benchmarks, Verified Production AI Results",
        canonical="/case-studies",
        schemas=[],
        body=co.case_body,
    ),
    dict(
        out="team.html", depth=0, active="team",
        title="Enterprise Systems Architects & Engineering Leadership | RisingPoint.io",
        desc="Meet the technology pioneers behind RisingPoint.io. Systems architects who have engineered national digital switches and industrial data platforms.",
        kw="RisingPoint Leadership, Enterprise Systems Architects, Rajesh Melwani",
        canonical="/team",
        schemas=[],
        body=co.team_body,
    ),
    dict(
        out="careers.html", depth=0, active="careers",
        title="Engineering Openings & Delivery Model | RisingPoint.io",
        desc="Join RisingPoint.io or explore our predictable 5-phase delivery process assigning dedicated AI architects from discovery to go-live.",
        kw="AI Engineering Jobs, Systems Architect Careers, AI Delivery Model",
        canonical="/careers",
        schemas=[],
        body=co.careers_body,
    ),
    dict(
        out="faq.html", depth=0, active="faq",
        title="Enterprise FAQ & Technical Knowledge Base | RisingPoint.io",
        desc="Full technical, compliance, security, and operational FAQ for RisingPoint.io. Learn about on-premises deployments, data privacy, and MLOps support.",
        kw="RisingPoint FAQ, Enterprise AI Security, Private Cloud AI Deployment, AI ROI Benchmarks",
        canonical="/faq",
        schemas=[],
        body=co.faq_body,
    ),
]


def resolve_schemas(specs):
    from layout import faq_schema, app_schema

    out = []
    for s in specs:
        if isinstance(s, dict):
            if "faq" in s:
                out.append(faq_schema(s["faq"]))
            elif s.get("app"):
                out.append(app_schema())
    return out


def main():
    for page in PAGES:
        p = "../" * page["depth"]
        html = (
            head(p, page["title"], page["desc"], page["kw"], page["canonical"],
                 resolve_schemas(page["schemas"]))
            + nav(p, page["active"])
            + page["body"](p)
            + footer(p)
        )
        path = os.path.join(ROOT, page["out"])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {page['out']}  ({len(html)//1024} KB)")


if __name__ == "__main__":
    main()
