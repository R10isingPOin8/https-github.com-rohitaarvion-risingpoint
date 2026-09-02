import os

from layout import head, nav, footer
import pages_home
import pages_capabilities as caps
import pages_industries as inds
import pages_company as co
import pages_security as sec
import pages_knowledge as kb

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES = [
    dict(
        out="index.html", depth=0, active="home",
        title="RisingPoint.io | Enterprise AI Agent Builder, Fintech & Autonomous Systems",
        desc="AI-native platform delivering custom Enterprise Agent Builders, sub-2s Voice AI, Fintech infrastructure, and AI Governance across EU, GCC, APAC, and North America.",
        kw="Enterprise AI Agent Builder, Autonomous Voice AI, Model Context Protocol, Zero-Trust AI, Process Automation, Conversational Agentic AI, Fintech AI Platform, AI Governance",
        canonical="/",
        schemas=[{"app": True}, {"faq": pages_home.FAQ_HOME}, {"people": True}],
        body=pages_home.body,
    ),
    dict(
        out="capabilities/intelligent-automation.html", depth=1, active="capabilities",
        title="Enterprise Agent Builder, MCP Studio & Multi-Agent Orchestration | RisingPoint.io",
        desc="Build multi-agent workflows on a visual drag-and-drop canvas with Python/TypeScript code nodes, 45 pre-built MCP tool bindings, and a regression and simulation workbench.",
        kw="Enterprise AI Agent Builder, Model Context Protocol, Multi-Agent Orchestration, Process Automation, MCP Studio",
        canonical="/capabilities/intelligent-automation",
        schemas=[{"app": True}],
        body=caps.auto_body,
    ),
    dict(
        out="capabilities/bi-analytics.html", depth=1, active="capabilities",
        title="Conversational Agentic AI & Sub-2s Voice Intelligence | RisingPoint.io",
        desc="Replace legacy BI dashboards with natural language data querying across chat and PSTN/SIP voice, backed by a governed Bronze-Silver-Gold lakehouse.",
        kw="Conversational Agentic AI, Autonomous Voice AI, Natural Language SQL, Replacing Power BI, Enterprise Data Lakehouse",
        canonical="/capabilities/bi-analytics",
        schemas=[],
        body=caps.bi_body,
    ),
    dict(
        out="capabilities/supply-chain-ai.html", depth=1, active="capabilities",
        title="Supply Chain AI Platform & Autonomous Procurement Agents | RisingPoint.io",
        desc="Optimize SCM operations with a two-layer AI architecture. Predictive demand forecasting coupled with autonomous digital workers and procurement ledger validation.",
        kw="Supply Chain AI, Autonomous Digital Workers, Demand Forecasting Engine, Procurement Ledger Validation",
        canonical="/capabilities/supply-chain-ai",
        schemas=[],
        body=caps.scm_body,
    ),
    dict(
        out="capabilities/ai-governance.html", depth=1, active="capabilities",
        title="AI Governance Engine, Model Drift Control & PII Redaction | RisingPoint.io",
        desc="Continuous model drift and bias monitoring, sub-5ms automated PII masking, GDPR/PDPA/PCI DSS/SOC2 compliance controls, and immutable cryptographic audit trails.",
        kw="AI Governance Engine, Model Drift Detection, PII Redaction, Immutable Audit Trail, Explainable AI Governance",
        canonical="/capabilities/ai-governance",
        schemas=[],
        body=caps.gov_body,
    ),
    dict(
        out="security.html", depth=0, active="security",
        title="Zero-Trust Security & AI Governance Architecture | RisingPoint.io",
        desc="Cryptographic encryption (AES-256 / TLS 1.3), sub-5ms security proxies, strict PII redaction, and global data sovereignty compliance (GDPR, PDPA, PCI DSS).",
        kw="Zero-Trust AI, AI Security Proxy, Sovereign Cloud AI, Air-Gapped AI Deployment, GDPR PDPA PCI DSS AI Compliance",
        canonical="/security",
        schemas=[{"faq": sec.FAQS}],
        body=sec.security_body,
    ),
    dict(
        out="industries/fintech-insurance.html", depth=1, active="industries",
        title="AI Fintech Solutions, Payment Infrastructure & Collections | RisingPoint.io",
        desc="Deploy full-stack digital banking platforms, AI-powered debt collections, real-time fraud scoring, DuitNow QR / ISO 8583 payment gateways, and insurance distribution workflows.",
        kw="AI Fintech Platform, AI Collections Platform, DuitNow QR Gateway, Fraud and Risk AI, AI Digital Banking Assistant, Dynamic Modular KYC, Insurance AI Workflows",
        canonical="/industries/fintech-insurance",
        schemas=[],
        body=inds.fintech_body,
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
        title="Enterprise AI & Fintech Case Studies | RisingPoint.io",
        desc="Quantified case studies detailing how leading enterprises use RisingPoint to deploy Agent Builders, Fintech platforms, Insurance distribution, and Conversational AI.",
        kw="Enterprise AI Case Studies, AI ROI Benchmarks, Fintech AI Case Study, Insurance AI Automation Results",
        canonical="/case-studies",
        schemas=[],
        body=co.case_body,
    ),
    dict(
        out="knowledge-hub.html", depth=0, active="knowledge",
        title="Knowledge Hub, Documentation & Technical FAQs | RisingPoint.io",
        desc="Explore RisingPoint's technical whitepapers, AI architectural frameworks, and enterprise FAQs for Agent Builders, Fintech, and AI Governance.",
        kw="AI Whitepapers, Model Context Protocol Documentation, Zero-Trust AI Proxy, Enterprise AI FAQ, AI Governance Insurance",
        canonical="/knowledge-hub",
        schemas=[{"faq": kb.FAQS}],
        body=kb.knowledge_body,
    ),
    dict(
        out="team.html", depth=0, active="team",
        title="Executive Leadership & Advisory Board | RisingPoint.io",
        desc="Meet the technology pioneers, medical directors, and enterprise governance leaders driving RisingPoint's global expansion across EU, GCC, APAC, and North America.",
        kw="RisingPoint Leadership, Rajesh Melwani, Aparup Sengupta, Enterprise AI Advisory Board",
        canonical="/team",
        schemas=[{"people": True}],
        body=co.team_body,
    ),
    dict(
        out="careers.html", depth=0, active="careers",
        title="30-Day Enterprise AI Deployment Model | RisingPoint.io",
        desc="Go from initial discovery to live production deployment in 30 days backed by dedicated solution architects, custom MCP integrations, and strict SLAs.",
        kw="30-Day AI Deployment, Enterprise AI Delivery Model, AI Engineering Jobs, Solutions Architect",
        canonical="/careers",
        schemas=[],
        body=co.careers_body,
    ),
    dict(
        out="faq.html", depth=0, active="faq",
        title="Enterprise FAQ & Technical Knowledge Base | RisingPoint.io",
        desc="Full technical, compliance, security, and operational FAQ for RisingPoint.io. Agent Builder architecture, fintech standards, sovereign deployments, and AI Governance.",
        kw="RisingPoint FAQ, Enterprise AI Security, Private Cloud AI Deployment, AI ROI Benchmarks, DuitNow QR ISO 8583",
        canonical="/faq",
        schemas=[{"faq": co.FAQ_PRODUCT + co.FAQ_DEPLOY + co.FAQ_SECURITY + co.FAQ_COMMERCIAL}],
        body=co.faq_body,
    ),
]


def resolve_schemas(specs):
    from layout import faq_schema, app_schema, people_schema

    out = []
    for s in specs:
        if isinstance(s, dict):
            if "faq" in s:
                out.append(faq_schema(s["faq"]))
            elif s.get("app"):
                out.append(app_schema())
            elif s.get("people"):
                out.extend(people_schema())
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
        os.makedirs(os.path.dirname(path) or ROOT, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {page['out']}  ({len(html)//1024} KB)")


if __name__ == "__main__":
    main()
