# RisingPoint.io — Corporate Website

Production-grade enterprise AI marketing site. Pure static HTML/CSS/JS — no frameworks, no build step required to view.

## Run it

Option 1 — any static server (recommended):

```bash
cd risingpoint-website
python3 -m http.server 8000
# open http://localhost:8000
```

Option 2 — simply open `index.html` in a browser (works offline, all assets are local).

Option 1 — Node, if preferred:

```bash
npx serve .
```

## Structure

```
index.html                  Home
security.html               Zero-Trust Security & AI Governance
knowledge-hub.html          Whitepapers + top-6 enterprise FAQs
case-studies.html           7 case studies, testimonials, client roster
team.html                   Leadership & advisory board
careers.html                30-day, 5-phase delivery model + open tracks
faq.html                    Filterable FAQ hub
capabilities/               4 capability pages
industries/                 5 industry verticals
assets/css/styles.css       Design system (brand tokens, components)
assets/js/main.js           Nav, dropdowns, reveals, counters, filters
assets/img/                 Logo mark + favicon (vector)
tools/                      Python generator that emits all HTML pages
```

## Regenerating pages

The HTML is generated from `tools/`. After editing any file in `tools/`:

```bash
python3 tools/build.py
```

## Notes

- Per-page SEO: unique meta titles/descriptions/keywords, canonical URLs, and JSON-LD structured data (Organization, SoftwareApplication, FAQPage).
- Brand palette: Deep Forest Obsidian (#02120C → #0B0F19), Production Emerald (#00E699 / #10B981), Cyber Violet (#8B5CF6), Electric Blue (#2563EB).
- CTA buttons currently link to `mailto:hello@risingpoint.io` — swap for a form endpoint when available.
- Copy is sourced from "RisingPoint Final Content 280826.docx". Two pages in that document have no
  standalone file here: `/fintech-solutions-1` lives at `industries/fintech-insurance.html`, and
  `/engagement` (the 30-day model) lives at `careers.html`. Add server-side redirects if the
  document's URLs need to resolve.
