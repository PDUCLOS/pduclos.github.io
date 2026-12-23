"""English content and English page functions for the /en/ version of the portfolio.

Each page function takes a helper namespace `h` (SITE, write, head, nav, FOOTER, hero,
matrix_table, tile, dots, e, arrow, badges, PROJECTS, competences_section) so this module
stays independent from build.py.
"""

# ---------------------------------------------------------------- data
STACK_EN = [
    ("Orchestration & pipelines", [("Apache Airflow", 4, "LyonFlow (28 DAGs), Stripe, Fraud, HVAC"),
                                   ("Kafka + Debezium (CDC)", 3, "Stripe"),
                                   ("Kubernetes CronJob", 2, "HVAC"),
                                   ("Databricks DLT / Asset Bundles", 2, "LyonFlow Databricks")]),
    ("Storage & modeling", [("PostgreSQL / pgvector / PostGIS", 4, "Buyvera (15M mov., 1M items), LyonFlow, Stripe, Fraud"),
                            ("SQL (analytics, spatial, OLAP)", 4, "all projects"),
                            ("Snowflake / dbt / Delta Lake", 3, "Rhône Distribution, Stripe, LyonFlow Databricks"),
                            ("Redis (feature store)", 3, "Stripe"),
                            ("MongoDB", 3, "Stripe"),
                            ("TimescaleDB", 3, "Predictive maintenance"),
                            ("ChromaDB (vector)", 3, "Maintenance copilot")]),
    ("Machine Learning", [("XGBoost / LightGBM", 4, "LyonFlow, Stripe, Fraud, HVAC, IRA"),
                          ("scikit-learn", 4, "all ML projects"),
                          ("Time series (Prophet, LSTM)", 3, "HVAC"),
                          ("Signal processing (SciPy)", 3, "Predictive maintenance"),
                          ("SHAP / explainability", 3, "HVAC")]),
    ("Generative AI & agents", [("Hybrid RAG (pgvector, BM25, tsvector, RRF)", 4, "Buyvera (10 languages, semantic router), ERP Copilot, Maintenance copilot"),
                                ("Local LLM (vLLM, Qwen2.5-AWQ, Qwen3-Embedding, MLX)", 4, "Buyvera (100% vLLM, 2 instances + router), ERP Copilot, Maintenance copilot"),
                                ("AI evaluation & compliance (harnesses, AI Act, GDPR)", 4, "Buyvera (200 / 2,000-q. benches, 2,019 turns, AI registry), ERP Copilot"),
                                ("LangChain LCEL / RAGAS", 3, "Maintenance copilot, ERP Copilot"),
                                ("Model Context Protocol", 3, "MCP servers")]),
    ("MLOps & quality", [("MLflow (tracking + registry)", 4, "LyonFlow, Stripe, Predictive maintenance"),
                         ("Drift & IAOps: Evidently / PSI", 4, "Buyvera (B-288), LyonFlow, Stripe, Predictive maintenance"),
                         ("pytest & Vitest (≈ 1,600 public tests)", 4, "LyonFlow 653, HVAC 559, MLindustrial 223… + Buyvera suites"),
                         ("GitHub Actions (ruff, mypy, bandit, CodeQL)", 4, "Buyvera, LyonFlow, Stripe, HVAC, RAG, MLindustrial"),
                         ("Prometheus / Grafana", 3, "LyonFlow, Maintenance copilot")]),
    ("Deployment & infrastructure", [("Docker / Docker Compose", 4, "Buyvera (full stack + offline kit), all production-grade projects"),
                                     ("FastAPI", 4, "Buyvera (11 RBAC profiles, 2FA TOTP), LyonFlow, Fraud, HVAC, RAG"),
                                     ("Nginx / Caddy, systemd, TLS, Linux VPS", 4, "Buyvera (app.buyvera.fr), LyonFlow"),
                                     ("Terraform (AWS)", 3, "Stripe"),
                                     ("Kubernetes (manifests)", 2, "HVAC, ERP Copilot")]),
    ("Reporting & business", [("React / TypeScript (Vite, Tailwind)", 3, "Buyvera (72 screens, 10 languages, Vitest)"),
                              ("Power BI / DAX / Power Query", 5, "Carrier, Buyvera BI"),
                              ("Streamlit", 4, "LyonFlow, Stripe, Fraud, HVAC, RAG"),
                              ("SAP / ERP", 4, "Carrier, Buyvera, 20 years in distribution"),
                              ("Advanced Excel / VBA", 5, "Carrier, Buyvera, Sales management"),
                              ("Governance / GDPR / AI Act", 4, "Buyvera (11 profiles, GDPR/AI Act audit), Rhône Distribution, Spotify, LyonFlow")]),
]

CERTIF_EN = {
    "title": "Architecte en intelligence artificielle (AI Architect)",
    "org": "Jedha",
    "rncp": "RNCP 38777",
    "level": "Level 7 (Master's level)",
    "year": "2026",
    "url": "https://www.francecompetences.fr/recherche/rncp/38777/",
}

# code, official title, short label, color, skills, tools (exact names from STACK_EN), projects (slugs)
BLOCS_EN = [
    ("BC01", "Design and lead data governance", "Governance", "#F59E0B",
     ["Design a data governance policy with stakeholders: regulatory compliance, quality, availability, security and privacy",
      "Promote the governance policy and ensure it is applied by the company's teams",
      "Train and raise awareness of data governance among all employees, including people with disabilities",
      "Regularly audit data management practices against local and international regulations (GDPR, AI Act)",
      "Assess data-related risks, especially quality and security risks"],
     ["Governance / GDPR / AI Act", "AI evaluation & compliance (harnesses, AI Act, GDPR)",
      "SQL (analytics, spatial, OLAP)", "pytest & Vitest (≈ 1,600 public tests)"],
     ["achats-negociation", "rhone-distribution", "gouvernance-spotify", "stripe-fraude-temps-reel", "csvtraitement", "lyonflow"]),
    ("BC02", "Design and deploy data architectures for AI", "Architecture", "#38BDF8",
     ["Identify architecture needs by analyzing technical and operational constraints and applicable standards",
      "Write the data architecture specifications",
      "Build logical and physical data models",
      "Design databases that meet performance, security, scalability and volume requirements",
      "Deploy virtual servers, in the cloud or on-premise, for AI model training and inference",
      "Design server clusters to increase computing capacity",
      "Set up infrastructure monitoring and optimization",
      "Document the architecture in an accessible way"],
     ["PostgreSQL / pgvector / PostGIS", "Snowflake / dbt / Delta Lake", "Redis (feature store)", "MongoDB",
      "TimescaleDB", "Terraform (AWS)", "Nginx / Caddy, systemd, TLS, Linux VPS", "Kubernetes (manifests)", "Prometheus / Grafana"],
     ["achats-negociation", "rhone-distribution", "stripe-fraude-temps-reel", "lyonflow", "maintenance-predictive", "marche-hvac"]),
    ("BC03", "Design and implement data pipelines for AI", "Pipelines", "#34D399",
     ["Design a real-time data management system suited to operational constraints",
      "Build ETL / ELT pipelines to move and transform data between systems",
      "Automate data flows",
      "Monitor data flows: quality and compliance with the governance policy",
      "Develop quality control and error correction procedures"],
     ["Apache Airflow", "Kafka + Debezium (CDC)", "Databricks DLT / Asset Bundles", "Kubernetes CronJob",
      "SQL (analytics, spatial, OLAP)"],
     ["achats-negociation", "rhone-distribution", "detection-fraude", "lyonflow", "stripe-fraude-temps-reel", "marche-hvac", "csvtraitement"]),
    ("BC04", "Build, deploy and manage AI solutions", "AI solutions", "#818CF8",
     ["Write the specifications of an AI solution: technical, economic and accessibility requirements",
      "Develop the AI algorithm suited to the training data and the specifications",
      "Build the APIs and interfaces that put the AI solution into production",
      "Design the continuous integration and deployment (CI/CD) pipelines of the solution",
      "Develop automatic model retraining scripts and evaluation harnesses",
      "Manage model performance in production through monitoring (Evidently, PSI, IAOps)"],
     ["XGBoost / LightGBM", "scikit-learn", "Time series (Prophet, LSTM)", "Signal processing (SciPy)",
      "SHAP / explainability", "Hybrid RAG (pgvector, BM25, tsvector, RRF)", "Local LLM (vLLM, Qwen2.5-AWQ, Qwen3-Embedding, MLX)",
      "AI evaluation & compliance (harnesses, AI Act, GDPR)", "LangChain LCEL / RAGAS",
      "Model Context Protocol", "MLflow (tracking + registry)", "Drift & IAOps: Evidently / PSI", "FastAPI",
      "Docker / Docker Compose", "GitHub Actions (ruff, mypy, bandit, CodeQL)", "React / TypeScript (Vite, Tailwind)", "Streamlit"],
     ["achats-negociation", "copilote-erp", "visiontrack", "lyonflow", "stripe-fraude-temps-reel", "detection-fraude",
      "copilot-maintenance", "maintenance-predictive", "marche-hvac", "mcp-open-data", "predictira"]),
    ("BUSINESS", "Lead a data project, from business need to decision", "Business & leadership", "#F472B6",
     ["Run a project end to end: scoping, business case, specifications, acceptance testing, deployment",
      "Translate a business need into KPIs and quantified decisions (Business Analyst)",
      "20 years in B2B industrial distribution: HVAC, energy, supply chain, key accounts",
      "Report to decision-makers: dashboards, business applications, presentations, business arguments"],
     ["Power BI / DAX / Power Query", "Advanced Excel / VBA", "SAP / ERP", "React / TypeScript (Vite, Tailwind)", "Streamlit"],
     ["achats-negociation", "buyvera-bi", "carrier-reporting", "pilotage-commercial-excel", "marche-hvac"]),
]

# Assessment passed for each block (RNCP 38777 assessment framework)
EPREUVES_EN = {
    "BC01": "Governance plan for an organization, presented and defended before the jury.",
    "BC02": "Professional case study: infrastructure plan, deployment code on GitHub, live production demo, oral defense.",
    "BC03": "Professional case study: pipeline plan, code on GitHub, live demo of the pipeline in production, oral defense.",
    "BC04": "Professional case study: AI solution, code and CI/CD pipeline on GitHub, live production demo, oral defense.",
}


# ---------------------------------------------------------------- pages
def page_projects_index(h):
    e, PROJECTS = h.e, h.PROJECTS
    path = "/en/projects/"
    body = h.hero("Projects", "// Portfolio", 'Projects — <span class="highlight">from business need to production</span>',
                  f"{len(PROJECTS)} documented projects: for each one, the business problem, the draw.io pipeline, "
                  "the tools and languages, the level of industrialization, the metrics and the acknowledged limitations.")
    body += h.projects_sections() + f"""
    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// MLOps maturity</span>
            <h2>Industrialization matrix</h2>
            <p style="margin-bottom:1.5rem">What is actually in place in each repository — from continuous integration to deployment.</p>
            {h.matrix_table()}
        </div>
    </section>
"""
    h.write(h.SITE / "en" / "projects" / "index.html",
            h.head("Projects — Patrice Duclos", "All of Patrice Duclos's data, ML and MLOps projects: pipelines, tools, metrics.", path)
            + h.nav(PROJECTS, path) + body + h.FOOTER)


def page_stack(h):
    e, PROJECTS = h.e, h.PROJECTS
    path = "/en/stack.html"
    groups = []
    for title, items in STACK_EN:
        rows = "".join(f"""<div class="skill-item" style="align-items:flex-start;gap:1rem">
                <span class="skill-name">{e(name)}<br><small class="code-caption">{e(where)}</small></span>{h.dots(lvl)}</div>"""
                       for name, lvl, where in items)
        groups.append(f'<div class="skill-group reveal"><h3 class="skill-group-title">{e(title)}</h3><div class="skill-items">{rows}</div></div>')
    langs = [("Python", "Main language: pipelines, ML, APIs, tests"), ("SQL", "PostgreSQL, pgvector, spatial, OLAP, Snowflake, dbt"),
             ("TypeScript", "React, Vite, Tailwind, Vitest (Buyvera)"), ("HCL", "Terraform AWS"),
             ("DAX / M", "Power BI, Power Query"), ("Bash", "Deployment, health checks"),
             ("YAML", "CI, Kubernetes, configs"), ("VBA", "Excel automation")]
    lang_html = "".join(f'<div class="kpi"><b style="font-size:1.2rem">{e(n)}</b><span>{e(d)}</span></div>' for n, d in langs)
    body = h.hero("MLOps stack", "// Skills proven by code",
                  '<span class="highlight">MLOps & Data</span> stack — every tool linked to a project',
                  "Self-assessed levels (1 to 5), each backed by at least one public repository or professional experience. "
                  "Click on the projects to see the tool in action.")
    body += f"""
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Languages</span>
            <h2>Languages used</h2>
            <div class="kpi-row">{lang_html}</div>
        </div>
    </section>
    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Tools</span>
            <h2>Tools by lifecycle stage</h2>
            <div class="skills-grid">{''.join(groups)}</div>
        </div>
    </section>
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Proof</span>
            <h2>Where to see each MLOps practice</h2>
            {h.matrix_table()}
        </div>
    </section>
"""
    h.write(h.SITE / "en" / "stack.html",
            h.head("MLOps Stack — Patrice Duclos", "Patrice Duclos's MLOps tools, languages and practices, linked to projects.", path)
            + h.nav(PROJECTS, path) + body + h.FOOTER)


def page_rh(h):
    PROJECTS, arrow = h.PROJECTS, h.arrow
    path = "/en/recruiters.html"
    objections = [
        ("“A business profile: does he really have the technical level?”",
         "Two RNCP certifications earned (RNCP is the French national qualification register): level 6, then level 7 (Master's level) "
         "Architecte en intelligence artificielle (AI Architect) in 2026, plus a Databricks certification, "
         "12 months at Carrier with three solutions still in use after I left, and an MLOps platform deployed <strong>in production</strong>. "
         "The move into data is done; what remains is 20 years of field experience that junior profiles don't have."),
        ("“Senior on the business side, but junior on the tech side?”",
         "The code is verifiable: ≈ 1,600 automated tests across public repos, plus Buyvera's test suites (architecture and AI-agent steering under versioned contracts, code reviews and blocking tests), CI, Docker, Airflow, MLflow, vLLM, Terraform. The <a href=\"/en/tech-profile.html\" style=\"color:var(--accent)\">tech profile page</a> details each proof."),
        ("“Why not a younger, less expensive profile?”",
         "Because the cost of a failed data project almost never comes from the code: it comes from a badly framed problem. "
         "I know how to talk to a sales director, a buyer, a maintenance technician — and translate their need into KPIs."),
        ("“Will he fit into a tech team?”",
         "My projects follow team standards: documented conventions, blocking tests in CI, "
         "architecture documentation, draw.io diagrams. Experience with team projects during training and in an international setting at Carrier."),
        ("“What kind of role?”",
         "AI Architect (data governance, data quality, Data & AI architectures, LLM / MLOps production delivery), in industry, energy, B2B distribution "
         "or supply chain — where combined business and AI expertise brings the most value. Lyon area, hybrid."),
    ]
    obj_html = "".join(f'<details class="objection"><summary>{q}</summary><p>{a}</p></details>' for q, a in objections)
    body = h.hero("Recruiters", "// For HR and hiring managers",
                  'Why hire me — <span class="highlight">in 2 minutes</span>',
                  "20 years in industrial distribution, a certified specialization in data and projects in production: "
                  "a profile that understands the business <strong>and</strong> delivers the technical solution.",
                  '<div class="btn-row"><a class="contact-btn contact-btn-primary" href="/en/#contact">Contact me ' + arrow() + '</a>'
                  '<a class="contact-btn contact-btn-secondary" href="/en/projects/">See the projects ' + arrow() + '</a></div>')
    body += f"""
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Value proposition</span>
            <h2>What I bring from the first month</h2>
            <p class="pitch pitch--warm" style="margin-bottom:2rem">I don't start with the data: I start with the question
               the decision-maker is asking. Then I build the tool that answers it — and I put it into production.</p>
            <div class="two-col">
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Current role</span><ul>
                    <li><strong>End-to-end Project Manager</strong> on an ongoing personal procurement project</li>
                    <li>Scoping, architecture, development, acceptance testing, deployment</li>
                    <li>Go-to-market: presentations and <a href="https://buyvera.fr/en/" style="color:var(--accent)">sales website</a></li>
                    <li><a href="/en/projects/achats-negociation.html" style="color:var(--accent)">See the project →</a></li></ul></div>
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Results at Carrier (12 months)</span><ul>
                    <li><strong>3 management solutions</strong> in production, still in use after I left</li>
                    <li><strong>12 daily SAP extracts</strong>, 12 countries, one reference dataset</li>
                    <li><strong>Customer promise</strong> measured: lead-time gaps across 12 countries</li></ul></div>
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Rare business expertise</span><ul>
                    <li><strong>20 years</strong> in B2B industrial distribution (Michaud Chailly, Descours &amp; Cabaud)</li>
                    <li>HVAC, energy, supply chain, key accounts</li>
                    <li>Immediate credibility with field teams</li></ul></div>
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">End-to-end delivery</span><ul>
                    <li>Product online: <a href="https://buyvera.fr/en/" style="color:var(--accent)">Buyvera</a>, sales website and demo</li>
                    <li>{len(PROJECTS)} documented projects, from need to API</li>
                    <li>Procurement business case: quantified levers, 8-phase plan, failure conditions</li></ul></div>
            </div>
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Soft skills</span>
            <h2>How I work</h2>
            <div class="two-col">
                <div class="arg-card arg-card--ok reveal"><span class="arg-label">What my projects show</span><ul>
                    <li><strong>Rigor</strong>: every project documents its limitations and the errors it fixed.</li>
                    <li><strong>Autonomy</strong>: LyonFlow designed, developed, deployed and operated on my own.</li>
                    <li><strong>Clear communication</strong>: dashboards designed per persona (user, operator, elected official).</li>
                    <li><strong>Results-driven</strong>: I measure impact, not activity.</li></ul></div>
                <div class="arg-card arg-card--ok reveal"><span class="arg-label">What I bring to a team</span><ul>
                    <li>A bridge between business teams and the data team: I speak both languages.</li>
                    <li>The maturity of a senior: prioritization, stakeholder management, negotiation.</li>
                    <li>Active technology watch: generative AI, agents (MCP), MLOps, Databricks.</li>
                    <li>Clear communication in French and English.</li></ul></div>
            </div>
        </div>
    </section>

    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Frequent objections</span>
            <h2>The questions you may be asking yourself</h2>
            {obj_html}
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Flagship projects</span>
            <h2>Three projects to look at first</h2>
            <div class="proj-grid">{''.join(h.tile(p) for p in PROJECTS if p['slug'] in ('lyonflow', 'carrier-reporting', 'achats-negociation'))}</div>
        </div>
    </section>

    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Education</span>
            <h2>Degrees and certifications</h2>
            <div class="certifications-grid">
                <div class="certification-card"><div class="certification-icon">🚀</div><div><h3 class="certification-title">Architecte en intelligence artificielle (AI Architect)</h3><p class="certification-org">Jedha — RNCP 38777, level 7 (Master's level) · <a href="/en/skills.html" style="color:var(--accent);text-decoration:none">4 blocks in detail →</a></p><span class="certification-year">2026 · earned ✓</span></div></div>
                <div class="certification-card"><div class="certification-icon">🎓</div><div><h3 class="certification-title">Data Science Developer-Designer</h3><p class="certification-org">Jedha / M2i — RNCP level 6 (Bachelor's level)</p><span class="certification-year">2024 – 2025</span></div></div>
                <div class="certification-card"><div class="certification-icon">📜</div><div><h3 class="certification-title">Databricks Lakehouse Fundamentals</h3><p class="certification-org">Databricks Academy</p><span class="certification-year">2025</span></div></div>
                <div class="certification-card"><div class="certification-icon">⚙️</div><div><h3 class="certification-title">DUT (2-year technical degree) in Mechanical and Production Engineering</h3><p class="certification-org">IUT B Villeurbanne</p><span class="certification-year">2000 – 2002</span></div></div>
            </div>
        </div>
    </section>
"""
    h.write(h.SITE / "en" / "recruiters.html",
            h.head("Why hire me — Patrice Duclos", "Recruiter brief: measured impact, industrial expertise, data projects in production.", path)
            + h.nav(PROJECTS, path) + body + h.FOOTER)


def page_tech(h):
    e, PROJECTS, arrow = h.e, h.PROJECTS, h.arrow
    path = "/en/tech-profile.html"
    proofs = [
        ("Data architecture", "PostgreSQL 16 + pgvector (15M mov., 1M items); Bronze/Silver/Gold medallion on PostgreSQL/PostGIS and Snowflake/dbt; Debezium CDC → Kafka.",
         "achats-negociation"),
        ("Orchestration", "28 Airflow DAGs (collection every 5 min, transforms, ML, maintenance); Buyvera nightly precalculations; Kubernetes CronJob.",
         "lyonflow"),
        ("ML lifecycle", "MLflow registry, leak-proof temporal split, features shared between training and serving, per-asset leakage guardrails.",
         "stripe-fraude-temps-reel"),
        ("Monitoring & IAOps", "Evidently / PSI drift, IAOps monitoring (B-288: SQL, CPU/RAM, AI registry, GDPR logs), automatic retraining.",
         "stripe-fraude-temps-reel"),
        ("Serving & operations", "FastAPI (11 RBAC profiles, 2FA TOTP), React/TypeScript (72 screens, 10 languages), Docker + Caddy/Nginx TLS, scripted backups & rollback.",
         "achats-negociation"),
        ("Generative AI & local LLM", "Private AI assistant (vLLM or EU-hosted API, isolated relay), multilingual pgvector+tsvector hybrid search (10 languages), versioned harnesses, AI Act/GDPR; RAGAS & MCP.",
         "achats-negociation"),
        ("Software quality", "≈ 1,600 public tests + Buyvera suites (pytest + Vitest), GitHub Actions CI (ruff, mypy, bandit, CodeQL), non-root Docker.",
         "marche-hvac"),
        ("Infrastructure as Code", "Terraform AWS: 3-AZ VPC, Multi-AZ RDS, MSK, ElastiCache, ECS Fargate, MWAA, KMS; Databricks Asset Bundles; costed FinOps.",
         "stripe-fraude-temps-reel"),
    ]
    by_slug = {p["slug"]: p for p in PROJECTS}
    proof_rows = "".join(f'<tr><td>{e(t)}</td><td>{d}</td><td><a href="/en/projects/{s}.html" style="color:var(--accent);text-decoration:none">{e(by_slug[s]["short"])} →</a></td></tr>'
                         for t, d, s in proofs)
    body = h.hero("Tech profile", "// For data / tech teams",
                  'Tech profile — <span class="highlight">the proof is in the code</span>',
                  "Certified AI Architect (RNCP 38777, Master's level), focused on data governance, data quality and production Data & AI systems. Here is what I can do, where to verify it, "
                  "and how I reason about trade-offs.",
                  '<div class="btn-row"><a class="contact-btn contact-btn-primary" href="https://github.com/PDUCLOS" target="_blank" rel="noopener">GitHub ' + arrow() + '</a>'
                  '<a class="contact-btn contact-btn-secondary" href="/en/stack.html">Detailed stack ' + arrow() + '</a></div>')
    body += f"""
    <section class="page-section">
        <div class="section-container">
            <div class="kpi-row">
                <div class="kpi"><b>≈ 1,600</b><span>tests in public repos</span></div>
                <div class="kpi"><b>28</b><span>Airflow DAGs</span></div>
                <div class="kpi"><b>6</b><span>repositories with CI</span></div>
                <div class="kpi"><b>{len(PROJECTS)}</b><span>pipelines in draw.io</span></div>
            </div>
            <span class="section-label">// Skills → proof</span>
            <h2>What I can do, and where to verify it</h2>
            <div class="table-wrap"><table class="stack-table">
                <thead><tr><th>Area</th><th>Concrete proof</th><th>Project</th></tr></thead>
                <tbody>{proof_rows}</tbody></table></div>
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Matrix</span>
            <h2>MLOps maturity by project</h2>
            {h.matrix_table()}
        </div>
    </section>

    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// How I reason</span>
            <h2>Engineering decisions I can discuss in an interview</h2>
            <div class="two-col">
                <div class="arg-card arg-card--tech reveal"><span class="arg-label">Architecture choices</span><ul>
                    <li><strong>3 specialized models rather than one</strong> (LyonFlow): MAE 5.8 → 3.2, because road features are noise for bikes.</li>
                    <li><strong>Custom PSI rather than Evidently everywhere</strong>: lightweight, no heavy dependency in Airflow; Evidently kept for reports.</li>
                    <li><strong>Python consumer rather than Flink</strong> when PyFlink doesn't compile on ARM64 — documented, with the Flink job as an option.</li>
                    <li><strong>A single hardened server</strong> before Kubernetes: complexity must be justified by the need.</li></ul></div>
                <div class="arg-card arg-card--tech reveal"><span class="arg-label">ML rigor</span><ul>
                    <li><strong>Temporal split</strong> so the model never “sees the future” (Stripe, HVAC).</li>
                    <li><strong>Same features at training and inference</strong>, in a fixed order, to avoid training/serving skew.</li>
                    <li><strong>Dropped a more accurate but unservable model</strong> (fraud V1 on PCA features).</li>
                    <li><strong>Judge a retrain on served performance</strong>, not just offline.</li></ul></div>
            </div>
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// All projects</span>
            <h2>Pipelines and code</h2>
            <div class="proj-grid">{''.join(h.tile(p) for p in PROJECTS)}</div>
        </div>
    </section>
"""
    h.write(h.SITE / "en" / "tech-profile.html",
            h.head("Tech profile — Patrice Duclos", "Data Science / MLOps tech profile: skills linked to proof in the code.", path)
            + h.nav(PROJECTS, path) + body + h.FOOTER)


def page_competences(h):
    path = "/en/skills.html"
    body = h.hero("Skills", "// AI Architect certification · RNCP 38777 · level 7",
                  'Skills — <span class="highlight">certified and proven</span> by code',
                  "My skills organized according to the four blocks of the Architecte en intelligence artificielle (AI Architect) certification "
                  "(Jedha, level 7, earned in 2026), complemented by twenty years of business leadership. "
                  "Filter by block, search for a tool, then open the project that puts it to work.")
    h.write(h.SITE / "en" / "skills.html",
            h.head("Skills — Patrice Duclos",
                   "Patrice Duclos's skills according to the RNCP 38777 AI Architect blocks: governance, architecture, pipelines, AI solutions.", path)
            + h.nav(h.PROJECTS, path) + body + h.competences_section() + h.FOOTER)
