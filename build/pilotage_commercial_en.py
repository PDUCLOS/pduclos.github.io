"""English version of pilotage_commercial.py (same structure, same facts)."""
from pilotage_commercial import MEDIA, PILOTAGE_COMMERCIAL as _FR

_CIRCUIT = """
<div class="table-wrap"><table class="stack-table">
    <thead><tr><th>When</th><th>Who</th><th>What happens</th></tr></thead>
    <tbody>
        <tr><td>Before the visit</td><td>Sales rep</td><td>Picks a customer: sales, quotes to chase, potential and open actions fit on one screen. Sets the goal of the visit.</td></tr>
        <tr><td>After the visit</td><td>Sales rep</td><td>Three points chosen from lists (the customer's issue, the answer given, the solution offered), then the next action and its date.</td></tr>
        <tr><td>Monday</td><td>Sales rep</td><td>Pastes the ERP export and sends the file. The field records stay in place.</td></tr>
        <tr><td>Monday</td><td>Sales manager</td><td>Brings the files together in a master workbook that keeps the history, then reads the checks.</td></tr>
        <tr><td>Afterwards</td><td>Management</td><td>A one-page summary to save as PDF, with no sales rep named.</td></tr>
    </tbody></table></div>
<p style="margin-top:1rem">This is not one more visit report: every value can be filtered, counted and turned into an action with the customer.</p>"""


def _shot(name, alt, caption):
    return (f'<div style="min-width:0"><div class="pipeline-figure" style="padding:.6rem"><img src="{MEDIA}/{name}.webp" alt="{alt}" '
            f'loading="lazy" draggable="false" style="min-width:0"></div><p class="code-caption">{caption}</p></div>')


_VUES = (
    '<div class="two-col" style="align-items:start">'
    + _shot("vue-client", "Customer 360 view: indicators, revenue, recorded needs and purchases by family, quotes, competitor prices and actions",
            "<strong>The sales rep</strong>, before the visit: the customer 360 view (in French).")
    + _shot("synthese-direction", "Management summary: indicators, monthly revenue, recorded needs and purchases by family",
            "<strong>Management</strong>, on Monday: the top of the summary page (in French).")
    + "</div><p class=\"code-caption\">Fictitious amounts from the demo dataset, not results. Customers and competitors are invented.</p>")

_REGLES = """
<p>People trust a dashboard only when its definitions are written down. The prototype includes a dictionary of <strong>23 business rules</strong>,
each with its definition, formula, source field and open question: revenue counted, credit notes, active or lost customer,
quote status, potential of a missing product family. They are starting assumptions, to be validated by the business before any real figure.</p>
<p style="margin-top:1rem"><strong>The trap avoided:</strong> every Monday brings a full export. Adding up three exports would count revenue
almost three times. The workbook keeps the whole history but only uses the latest version of each invoice and each quote.</p>
<p style="margin-top:1rem"><strong>22 checks</strong> compare each total with a second calculation. If a gap appears, the views must not be shown.</p>"""

_RGPD = """
<div class="table-wrap"><table class="stack-table">
    <thead><tr><th>Risk</th><th>Choice made in the prototype</th></tr></thead>
    <tbody>
        <tr><td>Contact names in files that travel</td><td>No contact, no phone number: a customer is a company and a code.</td></tr>
        <tr><td>Free comments about a person</td><td>No free-text field in the visit records: everything is chosen from a list.</td></tr>
        <tr><td>Monitoring of sales reps</td><td>No ranking; figures are read by customer and in total. Employees must be informed before use.</td></tr>
        <tr><td>Wrong data sent back to the ERP</td><td>Read-only exports, never any write-back.</td></tr>
        <tr><td>An AI assistant plugged in without rules</td><td>A dictionary describes every column. Using an assistant still has to be tested, then framed (GDPR, AI Act).</td></tr>
    </tbody></table></div>
<p style="margin-top:1rem">Before any real data: approval from IT and the data protection contact, and restricted access to the workbook.</p>"""

PILOTAGE_COMMERCIAL_EN = dict(
    slug="pilotage-commercial-excel",
    short="Sales management — field records in Excel",
    kicker="Excel · Python · Business rules · GDPR",
    badge="PROTOTYPE, FICTITIOUS DATA",
    title="Sales management in Excel — from the field to the next action",
    title_html='Sales management: <span class="highlight">from the field to the next action</span>',
    lead="Prototype for the sales force of a fictitious industrial distributor: each sales rep prepares visits and records needs, competitor prices "
         "and purchase forecasts in their own Excel workbook. On Monday, a master workbook brings everything together without counting the same invoice "
         "twice. Written business rules, cross-checks, no contact names, nothing written to the ERP.",
    kpis=[("2", "workbooks: sales rep and manager"), ("23", "written business rules"), ("22", "cross-checks"),
          ("0", "macros, 0 contact names")],
    links=[("See the screens", "#vues", True), ("Business rules", "#regles", False), ("GDPR", "#rgpd", False)],
    context=[
        "The ERP knows what the customer buys. What they buy elsewhere, at what price and what they plan to buy often stays in the sales rep's head. "
        "The prototype captures that knowledge without a CRM project, using a tool teams already have: Excel.",
        "I defined the workflow, the data to record and the compliance requirements. The workbooks are produced by Python scripts "
        "written with an AI assistant.",
        "<em>Data: everything is invented (50 customers, 10 families, sales, quotes, competitors). This is not client work.</em>",
    ],
    rh=[
        "<strong>Business first</strong>: 20 years of B2B field experience to know what a sales rep will agree to enter, and what they never will.",
        "<strong>An immediate gain for the person entering data</strong>: the customer view updates as soon as a line is complete.",
        "<strong>Figures you can challenge before they are displayed</strong>: definitions are written, with the question to settle.",
        "<strong>An honest status</strong>: a prototype, with what still has to be tried.",
    ],
    tech=[
        "Workbooks generated with <strong>Python</strong>: structured tables, drop-down lists, charts, locked reading sheets.",
        "<strong>Dated stacking</strong> of exports: the latest version of each document is used, the history stays.",
        "<strong>Latest submission</strong> per sales rep: older lines remain visible without entering the totals.",
        "<strong>Formulas only</strong>, no macros: nothing to authorise on the computer.",
        "<strong>Cross-checks</strong>: each total is compared with a second calculation, expected gap zero.",
    ],
    stages=[
        ("Sources", "source", ["Customer visit", "ERP exports: sales, quotes"]),
        ("Sales rep", "ui", ["Visits and 3 points", "Needs, prices, forecasts", "Customer 360 view"]),
        ("Monday", "ingest", ["File sent"]),
        ("Master workbook", "storage", ["Stacked field records", "Stacked exports"]),
        ("Rules", "process", ["Latest version used", "22 cross-checks"]),
        ("Reading", "serve", ["Monday view", "Management summary"]),
    ],
    edges=list(_FR["edges"]),
    band=("Excel without macros · generated with Python · read-only ERP exports · no contact names", "infra"),
    pipe_intro="The path of the data, from the visit to the summary. Animate the flow or click a block to follow its dependencies.",
    steps=[
        "<strong>Prepare</strong> — the sales rep picks the visits, sets a goal for each, and reads the customer 360 view.",
        "<strong>Record</strong> — needs, competitor prices, forecasts, quote outcomes: one line, drop-down lists.",
        "<strong>Submit</strong> — on Monday, they paste the ERP export and send the file.",
        "<strong>Combine</strong> — the manager stacks records and exports; the latest version is used.",
        "<strong>Check and read</strong> — 22 checks, then the Monday view and the one-page summary.",
    ],
    langs_note="Formula-based Excel workbooks, no macros, produced by Python scripts.",
    tags=["Excel", "Python", "ERP", "Business rules", "Data quality", "GDPR", "Sales management", "Business Analysis"],
    stack=[
        ("Excel", "Data entry, 360 views, master workbook, summary", "Start from the tool teams already use"),
        ("Python", "Generation of the workbooks and fictitious data", "A reproducible prototype, changed by re-running a script"),
        ("LibreOffice", "Recalculation and rendering of the workbooks", "Check the formulas outside Excel"),
        ("Dictionary", "Business rules and meaning of every column", "Shared definitions before figures"),
    ],
    snippets=[],
    limits=[
        "Prototype on fictitious data: no users, no client, no measured gain.",
        "Calculations checked with LibreOffice. Still to try: desktop Excel, data entry on a phone or tablet, and an AI assistant on the tables.",
        "The Monday merge is done by copy and paste. Next step: an automatic import with Power Query.",
        "Lead times, back orders, disputes and special prices are left out: they should be read in the ERP, not re-entered.",
    ],
    custom_sections=[
        ("circuit", "Workflow", "Data entry on the road, reading on Monday", _CIRCUIT),
        ("vues", "Screens", "Two readings of the same data", _VUES),
        ("regles", "Business rules", "Write the definitions before the charts", _REGLES),
        ("rgpd", "Compliance", "GDPR and AI: choices made at prototype stage", _RGPD),
    ],
    strengths=[
        "<strong>Data that leads to an action</strong>: three points per visit, then what to do and by when.",
        "<strong>Verifiable figures</strong>: 23 written rules, 22 cross-checks, no double counting between exports.",
        "<strong>Compliance by design</strong>: no contacts, no free-text field in the visit records, no ranking of sales reps.",
        "<strong>Light to try</strong>: Excel and exports, with no macros and no ERP connection.",
    ],
)
