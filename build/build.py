"""Build the multi-page portfolio: diagrams (draw.io -> SVG), project pages, audience pages, index nav.

Usage: python3 build/build.py   (from the site root or anywhere)
"""
import re
from pathlib import Path

from drawio import build_xml, write_and_export, slim_svg, DRAWIO_BIN
from pages import project_page, MATRIX_COLS, MARK
from projects import PROJECTS, GH, FEATURED
from render import head, nav, FOOTER, footer, badges, arrow, e
from i18n import T, MATRIX_COLS as MATRIX_COLS_I18N, home, project_path
from pages import marks
from presentations import DECKS, deck_page
from competences import section as competences_section, home_skills
import subprocess

SITE = Path(__file__).resolve().parent.parent
REPOS = SITE.parent / "repos"
DIAG = SITE / "diagrams"

# Existing diagrams from the project repositories, with sensitive strings masked before publication.
EXISTING = {
    "lyonflow-medallion": "lyonflowfull/présentation/drawio/01_flux_donnees_medallion.drawio",
    "lyonflow-infra": "lyonflowfull/présentation/drawio/02_infra_vps.drawio",
    "lyonflow-ml": "lyonflowfull/présentation/drawio/03_piliers_ml.drawio",
    "lyonflow-airflow": "lyonflowfull/présentation/drawio/04_pipeline_airflow.drawio",
    "stripe-architecture": "BLOC2-STRIPE/presentation/stripe_architecture_globale.drawio",
    "stripe-aws": "BLOC2-STRIPE/presentation/stripe_aws_cible.drawio",
    "fraude-pipeline": "BLOC3-FRAUD-DETECTION/docs/diagrams/02_pipeline.drawio",
    "achats-parcours": "Purchasingsolution/docs/schemas/drawio/presentation/02_parcours_tarif.drawio",
    "achats-cascade": "Purchasingsolution/docs/schemas/drawio/conference/03_cascade_rattachement_reelle.drawio",
    "achats-architecture": "Purchasingsolution/docs/schemas/drawio/architecture/ARCHITECTURE_PIPELINE.drawio",
    "achats-arch-pipeline": "Purchasingsolution/docs/schemas/drawio/architecture/01_pipeline_donnees.drawio",
    "achats-assistant-arbre": "Purchasingsolution/docs/schemas/drawio/rag_llm/05_arbre_decision_assistant.drawio",
    "achats-arch-deploiement": "Purchasingsolution/docs/schemas/drawio/architecture/04_deploiement_et_ci.drawio",
}
# Masking rules live in build/redact.local (gitignored, tab-separated "regex<TAB>replacement")
# so the sensitive values themselves never get published with the build script.
REDACT = [(re.compile(rx), repl) for rx, repl in (
    line.split("\t", 1) for line in (Path(__file__).with_name("redact.local").read_text(encoding="utf-8").splitlines())
    if line.strip() and not line.startswith("#"))]


def export_existing():
    for slug, rel in EXISTING.items():
        src = REPOS / rel
        xml = src.read_text(encoding="utf-8")
        for rx, repl in REDACT:
            xml = rx.sub(repl, xml)
        for rx, _ in REDACT:
            assert not rx.search(xml), (slug, rx.pattern)
        out = DIAG / f"{slug}.drawio"
        out.write_text(xml, encoding="utf-8")
        subprocess.run([DRAWIO_BIN, "-x", "-f", "svg", "-b", "10", "-o", str(DIAG / f"{slug}.svg"), str(out)],
                       check=True, capture_output=True, timeout=180)
        slim_svg(DIAG / f"{slug}.svg")
        print("  existing", slug)


def export_generated():
    for p in PROJECTS:
        xml = build_xml(f"{p['short']} — pipeline", p["stages"], p["edges"], p.get("band"))
        write_and_export(p["slug"], xml, DIAG)
        print("  generated", p["slug"])


def write(path, html):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("  page", path.relative_to(SITE))


def hero(path_label, kicker, title_html, lead, extra="", lang="fr"):
    return f"""
    <header class="page-hero">
        <div class="hero-bg-grid"></div>
        <div class="hero-glow hero-glow-1"></div>
        <div class="hero-content">
            <div class="breadcrumb"><a href="{home(lang)}">{T[lang]["home"]}</a> / {path_label}</div>
            <span class="project-tag" style="color:var(--accent)">{kicker}</span>
            <h1>{title_html}</h1>
            <p class="lead">{lead}</p>
            {extra}
        </div>
    </header>
"""


def matrix_table(projects=None, lang="fr"):
    projects = projects or PROJECTS
    mark = marks(lang)
    head_cells = "".join(f"<th>{label}</th>" for _, label in MATRIX_COLS_I18N[lang])
    rows = []
    for p in projects:
        if not p.get("matrix"):
            continue
        cells = "".join(f"<td>{mark[p['matrix'][k]][0]}</td>" for k, _ in MATRIX_COLS_I18N[lang])
        rows.append(f'<tr><td><a href="{project_path(p["slug"], lang)}">{e(p["short"])}</a></td>{cells}</tr>')
    return f"""<div class="table-wrap" style="overflow-x:auto"><table class="matrix">
        <thead><tr><th>{T[lang]["matrix_project"]}</th>{head_cells}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
        <p class="code-caption" style="margin-top:0.8rem">{T[lang]["matrix_caption"]}</p>"""


def tile(p, lang="fr", compact=False):
    if compact:
        return f"""<a class="proj-tile proj-tile--compact reveal" href="{project_path(p['slug'], lang)}">
        <span class="project-tag">{e(p['kicker'])}</span>
        <h3>{e(p['short'])}</h3>
        <div class="project-tech">{badges(p['tags'][:3])}</div>
    </a>"""
    return f"""<a class="proj-tile reveal" href="{project_path(p['slug'], lang)}">
        <span class="project-tag">{e(p['kicker'])}</span>
        <h3>{e(p['short'])}</h3>
        <p>{p['lead']}</p>
        <div class="project-tech">{badges(p['tags'][:6])}</div>
    </a>"""


def projects_sections(projects, lang="fr"):
    """Projets phares (grandes tuiles) puis autres projets (tuiles compactes)."""
    feat = [p for p in projects if p["slug"] in FEATURED]
    rest = [p for p in projects if p["slug"] not in FEATURED]
    t = {"fr": ("// Projets phares", "Les projets à voir en premier", "// Autres projets",
                "Expérience professionnelle, études de cas de certification et outils"),
         "en": ("// Flagship projects", "The projects to see first", "// Other projects",
                "Professional experience, certification case studies and tools")}[lang]
    return f"""
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">{t[0]}</span>
            <h2>{t[1]}</h2>
            <div class="proj-grid">{''.join(tile(p, lang) for p in feat)}</div>
        </div>
    </section>
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">{t[2]}</span>
            <h2>{t[3]}</h2>
            <div class="proj-grid proj-grid--compact">{''.join(tile(p, lang, compact=True) for p in rest)}</div>
        </div>
    </section>
"""


# ---------------------------------------------------------------- pages
def page_projects_index():
    path = "/projets/"
    body = hero("Projets", "// Portfolio", 'Projets — <span class="highlight">du besoin métier à la production</span>',
                f"{len(PROJECTS)} projets documentés : pour chacun, le problème métier, le pipeline en draw.io, "
                "les outils et langages, le niveau d'industrialisation, les métriques et les limites assumées.")
    body += projects_sections(PROJECTS) + f"""
    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Maturité MLOps</span>
            <h2>Matrice d'industrialisation</h2>
            <p style="margin-bottom:1.5rem">Ce qui est réellement en place dans chaque dépôt — de l'intégration continue au déploiement.</p>
            {matrix_table()}
        </div>
    </section>
"""
    write(SITE / "projets" / "index.html",
          head("Projets — Patrice Duclos", "Tous les projets data, ML et MLOps de Patrice Duclos : pipelines, outils, métriques.", path)
          + nav(PROJECTS, path) + body + FOOTER)


STACK = [
    ("Orchestration & pipelines", [("Apache Airflow", 4, "LyonFlow (28 DAGs), Stripe, Fraude, HVAC"),
                                   ("Kafka + Debezium (CDC)", 3, "Stripe"),
                                   ("Kubernetes CronJob", 2, "HVAC"),
                                   ("Databricks DLT / Asset Bundles", 2, "LyonFlow Databricks")]),
    ("Stockage & modélisation", [("PostgreSQL / pgvector / PostGIS", 4, "Buyvera (15 M mouv., 1 M réf.), LyonFlow, Stripe, Fraude"),
                                 ("SQL (analytique, spatial, OLAP)", 4, "tous les projets"),
                                 ("Snowflake / dbt / Delta Lake", 3, "Rhône Distribution, Stripe, LyonFlow Databricks"),
                                 ("Redis (feature store)", 3, "Stripe"),
                                 ("MongoDB", 3, "Stripe"),
                                 ("TimescaleDB", 3, "Maintenance prédictive"),
                                 ("ChromaDB (vectoriel)", 3, "Copilote maintenance")]),
    ("Machine Learning", [("XGBoost / LightGBM", 4, "LyonFlow, Stripe, Fraude, HVAC, IRA"),
                          ("scikit-learn", 4, "tous les projets ML"),
                          ("Séries temporelles (Prophet, LSTM)", 3, "HVAC"),
                          ("Traitement du signal (SciPy)", 3, "Maintenance prédictive"),
                          ("SHAP / explicabilité", 3, "HVAC")]),
    ("IA générative & agents", [("RAG hybride (pgvector, BM25, tsvector, RRF)", 4, "Buyvera (10 langues, routeur sémantique), Copilote ERP, Copilote maintenance"),
                                ("LLM local (vLLM, Qwen2.5-AWQ, Qwen3-Embedding, MLX)", 4, "Buyvera (100 % vLLM, 2 instances + routeur), Copilote ERP, Copilote maintenance"),
                                ("Évaluation & conformité IA (harnais, AI Act, RGPD)", 4, "Buyvera (bancs 200 / 2 000 q., 2 019 tours, registre IA), Copilote ERP"),
                                ("LangChain LCEL / RAGAS", 3, "Copilote maintenance, Copilote ERP"),
                                ("Model Context Protocol", 3, "Serveurs MCP")]),
    ("MLOps & qualité", [("MLflow (tracking + registry)", 4, "LyonFlow, Stripe, Maintenance prédictive"),
                         ("Drift & IAOps : Evidently / PSI", 4, "Buyvera (B-288), LyonFlow, Stripe, Maintenance prédictive"),
                         ("pytest & Vitest (≈ 1 600 tests publics)", 4, "LyonFlow 653, HVAC 559, MLindustrial 223… + suites Buyvera"),
                         ("GitHub Actions (ruff, mypy, bandit, CodeQL)", 4, "Buyvera, LyonFlow, Stripe, HVAC, RAG, MLindustrial"),
                         ("Prometheus / Grafana", 3, "LyonFlow, Copilote maintenance")]),
    ("Déploiement & infrastructure", [("Docker / Docker Compose", 4, "Buyvera (pile complète + kit hors ligne), tous les projets industrialisés"),
                                      ("FastAPI", 4, "Buyvera (11 profils RBAC, 2FA TOTP), LyonFlow, Fraude, HVAC, RAG"),
                                      ("Nginx / Caddy, systemd, TLS, VPS Linux", 4, "Buyvera (app.buyvera.fr), LyonFlow"),
                                      ("Terraform (AWS)", 3, "Stripe"),
                                      ("Kubernetes (manifests)", 2, "HVAC, Copilote ERP")]),
    ("Restitution & métier", [("React / TypeScript (Vite, Tailwind)", 3, "Buyvera (72 écrans, 10 langues, Vitest)"),
                              ("Power BI / DAX / Power Query", 5, "Carrier, Buyvera BI"),
                              ("Streamlit", 4, "LyonFlow, Stripe, Fraude, HVAC, RAG"),
                              ("SAP / ERP", 4, "Carrier, Buyvera, 20 ans de distribution"),
                              ("Excel avancé / VBA", 5, "Carrier, Buyvera, Pilotage commercial"),
                              ("Gouvernance / RGPD / AI Act", 4, "Buyvera (11 profils, audit RGPD/AI Act), Rhône Distribution, Spotify, LyonFlow")]),
]


def dots(n):
    return '<div class="skill-level">' + "".join(
        f'<span class="skill-dot{" active" if i < n else ""}"></span>' for i in range(5)) + "</div>"


def page_stack():
    path = "/stack.html"
    groups = []
    for title, items in STACK:
        rows = "".join(f"""<div class="skill-item" style="align-items:flex-start;gap:1rem">
                <span class="skill-name">{e(name)}<br><small class="code-caption">{e(where)}</small></span>{dots(lvl)}</div>"""
                       for name, lvl, where in items)
        groups.append(f'<div class="skill-group reveal"><h3 class="skill-group-title">{e(title)}</h3><div class="skill-items">{rows}</div></div>')
    langs = [("Python", "Langage principal : pipelines, ML, API, tests"), ("SQL", "PostgreSQL, pgvector, spatial, OLAP, Snowflake, dbt"),
             ("TypeScript", "React, Vite, Tailwind, Vitest (Buyvera)"), ("HCL", "Terraform AWS"),
             ("DAX / M", "Power BI, Power Query"), ("Bash", "Déploiement, health checks"),
             ("YAML", "CI, Kubernetes, configs"), ("VBA", "Automatisation Excel")]
    lang_html = "".join(f'<div class="kpi"><b style="font-size:1.2rem">{e(n)}</b><span>{e(d)}</span></div>' for n, d in langs)
    body = hero("Stack MLOps", "// Compétences prouvées par le code",
                'Stack <span class="highlight">MLOps & Data</span> — chaque outil relié à un projet',
                "Niveaux auto-évalués (1 à 5), chacun adossé à au moins un dépôt public ou une expérience professionnelle. "
                "Cliquez sur les projets pour voir l'outil en situation.")
    body += f"""
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Langages</span>
            <h2>Langages utilisés</h2>
            <div class="kpi-row">{lang_html}</div>
        </div>
    </section>
    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Outils</span>
            <h2>Outils par étape du cycle de vie</h2>
            <div class="skills-grid">{''.join(groups)}</div>
        </div>
    </section>
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Preuves</span>
            <h2>Où voir chaque pratique MLOps</h2>
            {matrix_table()}
        </div>
    </section>
"""
    write(SITE / "stack.html",
          head("Stack MLOps — Patrice Duclos", "Outils, langages et pratiques MLOps de Patrice Duclos, reliés aux projets.", path)
          + nav(PROJECTS, path) + body + FOOTER)


def page_rh():
    path = "/profil-rh.html"
    objections = [
        ("« Un profil métier : a-t-il vraiment le niveau technique ? »",
         "Deux certifications RNCP obtenues (niveau 6, puis niveau 7 Bac+5 Architecte en intelligence artificielle en 2026), une certification Databricks, "
         "12 mois chez Carrier avec trois dispositifs restés en service après mon départ, et une plateforme MLOps déployée <strong>en production</strong>. "
         "Le passage à la data est acquis ; ce qui reste, c'est 20 ans de terrain que les profils juniors n'ont pas."),
        ("« Senior métier, mais junior technique ? »",
         "Le code est vérifiable : ≈ 1 600 tests automatisés sur les dépôts publics, plus les suites de Buyvera (pilote d'architecture et d'agents IA sous contrats versionnés, revues de code et tests bloquants), CI, Docker, Airflow, MLflow, vLLM, Terraform. La <a href=\"/profil-tech.html\" style=\"color:var(--accent)\">page technique</a> détaille chaque preuve."),
        ("« Pourquoi pas un profil plus jeune et moins cher ? »",
         "Parce que le coût d'un projet data raté ne vient presque jamais du code : il vient d'un problème mal posé. "
         "Je sais parler à un directeur commercial, un acheteur, un technicien de maintenance — et traduire leur besoin en indicateurs."),
        ("« Saura-t-il s'intégrer dans une équipe tech ? »",
         "Mes projets suivent les standards d'équipe : conventions documentées, tests bloquants en CI, "
         "documentation d'architecture, diagrammes draw.io. Expérience de projets d'équipe en formation et en contexte international chez Carrier."),
        ("« Quel type de poste ? »",
         "Architecte en intelligence artificielle (gouvernance, qualité des données, architectures Data & IA, déploiement LLM / MLOps), dans l'industrie, l'énergie, la distribution B2B "
         "ou la supply chain — là où la double compétence métier + IA a le plus de valeur. Région lyonnaise, hybride."),
    ]
    obj_html = "".join(f'<details class="objection"><summary>{q}</summary><p>{a}</p></details>' for q, a in objections)
    body = hero("Recruteurs", "// Pour les RH et managers",
                'Pourquoi me recruter — <span class="highlight">en 2 minutes</span>',
                "20 ans de distribution industrielle, une spécialisation data certifiée et des projets en production : "
                "un profil qui comprend le métier <strong>et</strong> livre la solution technique.",
                '<div class="btn-row"><a class="contact-btn contact-btn-primary" href="/#contact">Me contacter ' + arrow() + '</a>'
                '<a class="contact-btn contact-btn-secondary" href="/projets/">Voir les projets ' + arrow() + '</a></div>')
    body += f"""
    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Proposition de valeur</span>
            <h2>Ce que j'apporte dès le premier mois</h2>
            <p class="pitch pitch--warm" style="margin-bottom:2rem">Je ne commence pas par les données : je commence par la question
               que se pose le décideur. Puis je construis l'outil qui y répond — et je le mets en production.</p>
            <div class="two-col">
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Rôle actuel</span><ul>
                    <li><strong>Chef de projet de bout en bout</strong> sur un projet achats personnel, en cours</li>
                    <li>Cadrage, architecture, développement, recette, déploiement</li>
                    <li>Mise en marché : présentations et <a href="https://buyvera.fr/" style="color:var(--accent)">site commercial</a></li>
                    <li><a href="/projets/achats-negociation.html" style="color:var(--accent)">Voir le projet →</a></li></ul></div>
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Résultats chez Carrier (12 mois)</span><ul>
                    <li><strong>3 dispositifs</strong> de pilotage en production, restés en service après mon départ</li>
                    <li><strong>12 extractions SAP</strong> quotidiennes, 12 pays, un référentiel unique</li>
                    <li><strong>Promesse client</strong> mesurée : écarts de délais sur 12 pays</li></ul></div>
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Expertise métier rare</span><ul>
                    <li><strong>20 ans</strong> en distribution industrielle B2B (Michaud Chailly, Descours &amp; Cabaud)</li>
                    <li>HVAC, énergie, supply chain, grands comptes</li>
                    <li>Crédibilité immédiate face aux équipes terrain</li></ul></div>
                <div class="arg-card arg-card--rh reveal"><span class="arg-label">Livraison de bout en bout</span><ul>
                    <li>Produit en ligne : <a href="https://buyvera.fr/" style="color:var(--accent)">Buyvera</a>, site commercial et démonstration</li>
                    <li>{len(PROJECTS)} projets documentés, du besoin à l'API</li>
                    <li>Business case achats : leviers chiffrés, plan en 8 lots, conditions d'échec</li></ul></div>
            </div>
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Savoir-être</span>
            <h2>Comment je travaille</h2>
            <div class="two-col">
                <div class="arg-card arg-card--ok reveal"><span class="arg-label">Ce que disent mes projets</span><ul>
                    <li><strong>Rigueur</strong> : chaque projet documente ses limites et ses erreurs corrigées.</li>
                    <li><strong>Autonomie</strong> : LyonFlow conçu, développé, déployé et exploité seul.</li>
                    <li><strong>Pédagogie</strong> : dashboards pensés par persona (usager, opérateur, élu).</li>
                    <li><strong>Sens du résultat</strong> : je mesure l'impact, pas l'activité.</li></ul></div>
                <div class="arg-card arg-card--ok reveal"><span class="arg-label">Ce que j'apporte à une équipe</span><ul>
                    <li>Un pont entre métiers et équipe data : je parle les deux langues.</li>
                    <li>La maturité d'un senior : priorisation, gestion des parties prenantes, négociation.</li>
                    <li>Une veille active : IA générative, agents (MCP), MLOps, Databricks.</li>
                    <li>Une communication claire en français et en anglais.</li></ul></div>
            </div>
        </div>
    </section>

    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Objections fréquentes</span>
            <h2>Les questions que vous vous posez peut-être</h2>
            {obj_html}
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Projets phares</span>
            <h2>Trois projets à regarder en priorité</h2>
            <div class="proj-grid">{''.join(tile(p) for p in PROJECTS if p['slug'] in ('lyonflow', 'carrier-reporting', 'achats-negociation'))}</div>
        </div>
    </section>

    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Formation</span>
            <h2>Diplômes et certifications</h2>
            <div class="certifications-grid">
                <div class="certification-card"><div class="certification-icon">🚀</div><div><h3 class="certification-title">Architecte en intelligence artificielle</h3><p class="certification-org">Jedha — RNCP 38777, niveau 7 (Bac+5) · <a href="/competences.html" style="color:var(--accent);text-decoration:none">4 blocs détaillés →</a></p><span class="certification-year">2026 · obtenue ✓</span></div></div>
                <div class="certification-card"><div class="certification-icon">🎓</div><div><h3 class="certification-title">Concepteur Développeur en Sciences des Données</h3><p class="certification-org">Jedha / M2i — RNCP niveau 6 (Bac+4)</p><span class="certification-year">2024 – 2025</span></div></div>
                <div class="certification-card"><div class="certification-icon">📜</div><div><h3 class="certification-title">Databricks Lakehouse Fundamentals</h3><p class="certification-org">Databricks Academy</p><span class="certification-year">2025</span></div></div>
                <div class="certification-card"><div class="certification-icon">⚙️</div><div><h3 class="certification-title">DUT Génie Mécanique et Productique</h3><p class="certification-org">IUT B Villeurbanne</p><span class="certification-year">2000 – 2002</span></div></div>
            </div>
        </div>
    </section>
"""
    write(SITE / "profil-rh.html",
          head("Pourquoi me recruter — Patrice Duclos", "Argumentaire recruteur : impact mesuré, expertise industrielle, projets data en production.", path)
          + nav(PROJECTS, path) + body + FOOTER)


def page_tech():
    path = "/profil-tech.html"
    proofs = [
        ("Architecture de données", "PostgreSQL 16 + pgvector (15 M mouv., 1 M réf.) ; Medallion Bronze/Silver/Gold sur PostgreSQL/PostGIS et Snowflake/dbt ; CDC Debezium → Kafka.",
         "achats-negociation"),
        ("Orchestration", "28 DAGs Airflow (collecte */5 min, transforms, ML, maintenance) ; précalculs nocturnes Buyvera ; CronJob Kubernetes.",
         "lyonflow"),
        ("Cycle de vie ML", "MLflow registry, split temporel anti-fuite, features partagées train/serve, garde-fous de fuite par actif.",
         "stripe-fraude-temps-reel"),
        ("Monitoring & IAOps", "Dérive Evidently / PSI, supervision IAOps (B-288 : SQL, CPU/RAM, registre IA, logs RGPD), réentraînement automatique.",
         "stripe-fraude-temps-reel"),
        ("Serving & exploitation", "FastAPI (11 profils RBAC, 2FA TOTP), React/TypeScript (72 écrans, 10 langues), Docker + Caddy/Nginx TLS, sauvegardes & rollback scriptés.",
         "achats-negociation"),
        ("IA générative & LLM local", "Assistant IA privé (vLLM ou API UE, relais isolé), recherche hybride pgvector+tsvector en 10 langues, harnais versionnés, AI Act/RGPD ; RAGAS & MCP.",
         "achats-negociation"),
        ("Qualité logicielle", "≈ 1 600 tests publics + suites Buyvera (pytest + Vitest), CI GitHub Actions (ruff, mypy, bandit, CodeQL), Docker non-root.",
         "marche-hvac"),
        ("Infrastructure as Code", "Terraform AWS : VPC 3 AZ, RDS Multi-AZ, MSK, ElastiCache, ECS Fargate, MWAA, KMS ; Databricks Asset Bundles ; FinOps chiffré.",
         "stripe-fraude-temps-reel"),
    ]
    by_slug = {p["slug"]: p for p in PROJECTS}
    proof_rows = "".join(f'<tr><td>{e(t)}</td><td>{d}</td><td><a href="/projets/{s}.html" style="color:var(--accent);text-decoration:none">{e(by_slug[s]["short"])} →</a></td></tr>'
                         for t, d, s in proofs)
    body = hero("Profil technique", "// Pour les équipes data / tech",
                'Profil technique — <span class="highlight">les preuves dans le code</span>',
                "Architecte en intelligence artificielle (RNCP 38777, niveau 7), orienté gouvernance, qualité des données et mise en production Data & IA. Voici ce que je sais faire, où le vérifier, "
                "et comment je raisonne sur les compromis.",
                '<div class="btn-row"><a class="contact-btn contact-btn-primary" href="https://github.com/PDUCLOS" target="_blank" rel="noopener">GitHub ' + arrow() + '</a>'
                '<a class="contact-btn contact-btn-secondary" href="/stack.html">Stack détaillée ' + arrow() + '</a></div>')
    body += f"""
    <section class="page-section">
        <div class="section-container">
            <div class="kpi-row">
                <div class="kpi"><b>≈ 1 600</b><span>tests sur dépôts publics</span></div>
                <div class="kpi"><b>28</b><span>DAGs Airflow en prod</span></div>
                <div class="kpi"><b>6</b><span>dépôts avec CI</span></div>
                <div class="kpi"><b>{len(PROJECTS)}</b><span>pipelines en draw.io</span></div>
            </div>
            <span class="section-label">// Compétences → preuves</span>
            <h2>Ce que je sais faire, et où le vérifier</h2>
            <div class="table-wrap"><table class="stack-table">
                <thead><tr><th>Domaine</th><th>Preuve concrète</th><th>Projet</th></tr></thead>
                <tbody>{proof_rows}</tbody></table></div>
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Matrice</span>
            <h2>Maturité MLOps par projet</h2>
            {matrix_table()}
        </div>
    </section>

    <section class="page-section">
        <div class="section-container">
            <span class="section-label">// Façon de raisonner</span>
            <h2>Décisions d'ingénierie dont je peux parler en entretien</h2>
            <div class="two-col">
                <div class="arg-card arg-card--tech reveal"><span class="arg-label">Choix d'architecture</span><ul>
                    <li><strong>3 modèles spécialisés plutôt qu'un</strong> (LyonFlow) : MAE 5,8 → 3,2, car les features routières sont du bruit pour les vélos.</li>
                    <li><strong>PSI maison plutôt qu'Evidently partout</strong> : léger, sans dépendance lourde dans Airflow ; Evidently gardé pour les rapports.</li>
                    <li><strong>Consommateur Python plutôt que Flink</strong> quand PyFlink ne compile pas sur ARM64 — documenté, avec le job Flink en option.</li>
                    <li><strong>Serveur unique durci</strong> avant Kubernetes : la complexité doit être justifiée par le besoin.</li></ul></div>
                <div class="arg-card arg-card--tech reveal"><span class="arg-label">Rigueur ML</span><ul>
                    <li><strong>Split temporel</strong> pour ne jamais « voir le futur » (Stripe, HVAC).</li>
                    <li><strong>Mêmes features à l'entraînement et à l'inférence</strong>, ordre figé, pour éviter le training/serving skew.</li>
                    <li><strong>Abandon d'un modèle plus précis mais non servable</strong> (fraude V1 sur features PCA).</li>
                    <li><strong>Juger un retrain sur la performance servie</strong>, pas seulement offline.</li></ul></div>
            </div>
        </div>
    </section>

    <section class="page-section alt">
        <div class="section-container">
            <span class="section-label">// Tous les projets</span>
            <h2>Pipelines et code</h2>
            <div class="proj-grid">{''.join(tile(p) for p in PROJECTS)}</div>
        </div>
    </section>
"""
    write(SITE / "profil-tech.html",
          head("Profil technique — Patrice Duclos", "Profil technique Data Science / MLOps : compétences reliées aux preuves dans le code.", path)
          + nav(PROJECTS, path) + body + FOOTER)


def page_competences():
    path = "/competences.html"
    body = hero("Compétences", "// Certification Architecte en IA · RNCP 38777 · niveau 7",
                'Compétences — <span class="highlight">certifiées et prouvées</span> par le code',
                "Mes compétences organisées selon les quatre blocs de la certification Architecte en intelligence artificielle "
                "(Jedha, niveau 7, obtenue en 2026), complétées par vingt ans de pilotage métier. "
                "Filtrez par bloc, cherchez un outil, puis ouvrez le projet qui le met en œuvre.")
    write(SITE / "competences.html",
          head("Compétences — Patrice Duclos",
               "Compétences de Patrice Duclos selon les blocs RNCP 38777 Architecte en IA : gouvernance, architecture, pipelines, solutions d'IA.", path)
          + nav(PROJECTS, path) + body + competences_section(STACK, PROJECTS) + FOOTER)


def patch_index(idx=None, projects=None, lang="fr", stack=None):
    """Replace nav, tiles and skills in a hand-edited home page between markers, keep the rest."""
    idx = idx or SITE / "index.html"
    projects = projects or PROJECTS
    html = idx.read_text(encoding="utf-8")
    new_nav = "<!-- NAV:START -->\n" + nav(projects, home(lang), lang) + "    <!-- NAV:END -->"
    html, n = re.subn(r"<!-- NAV:START -->.*?<!-- NAV:END -->", lambda _: new_nav, html, flags=re.S)
    assert n == 1, "NAV markers missing in " + str(idx)
    tiles = "<!-- TILES:START -->\n" + "".join(tile(p, lang) for p in projects if p["slug"] not in ("lyonflow", "carrier-reporting", "achats-negociation")) + "\n<!-- TILES:END -->"
    html, n = re.subn(r"<!-- TILES:START -->.*?<!-- TILES:END -->", lambda _: tiles, html, flags=re.S)
    assert n == 1, "TILES markers missing in " + str(idx)
    html, n = re.subn(r"<!-- SKILLS:START -->.*?<!-- SKILLS:END -->", lambda _: home_skills(stack or STACK, lang), html, flags=re.S)
    assert n == 1, "SKILLS markers missing in " + str(idx)
    idx.write_text(html, encoding="utf-8")
    print("  patched", idx.relative_to(SITE))


def build_en():
    """English site under /en/ : same generator, English content (projects_en, site_en)."""
    from functools import partial
    from types import SimpleNamespace
    import site_en
    from projects_en import PROJECTS as PROJECTS_EN
    en = "en"
    h = SimpleNamespace(
        SITE=SITE, write=write, FOOTER=footer(en), e=e, arrow=arrow, badges=badges, dots=dots, PROJECTS=PROJECTS_EN,
        head=partial(head, lang=en), nav=partial(nav, lang=en), hero=partial(hero, lang=en),
        matrix_table=partial(matrix_table, PROJECTS_EN, en), tile=partial(tile, lang=en),
        projects_sections=lambda: projects_sections(PROJECTS_EN, en),
        competences_section=lambda: competences_section(site_en.STACK_EN, PROJECTS_EN, en))
    for p in PROJECTS_EN:
        write(SITE / "en" / "projects" / f"{p['slug']}.html", project_page(p, PROJECTS_EN, en))
    site_en.page_projects_index(h); site_en.page_stack(h); site_en.page_rh(h); site_en.page_tech(h)
    site_en.page_competences(h)
    patch_index(SITE / "en" / "index.html", PROJECTS_EN, en, site_en.STACK_EN)


if __name__ == "__main__":
    import sys
    DIAG.mkdir(exist_ok=True)
    if "--no-diagrams" not in sys.argv:
        print("diagrams"); export_generated(); export_existing()
    print("pages")
    for p in PROJECTS:
        write(SITE / "projets" / f"{p['slug']}.html", project_page(p, PROJECTS))
    for d in DECKS:
        write(SITE / "presentations" / f"{d['slug']}.html", deck_page(d, PROJECTS))
    page_projects_index(); page_stack(); page_competences(); page_rh(); page_tech(); patch_index()
    print("pages (en)")
    build_en()
