"""Pilotage commercial sous Excel : maquette de relevés terrain pour un distributeur industriel fictif.

Faits comptés dans les classeurs le 23/12/2026 : 23 règles métier, 22 contrôles croisés, 3 exports hebdomadaires empilés, aucune macro.
Statut honnête : maquette sur données fictives, calculs vérifiés avec LibreOffice ; ni client, ni usage réel.
Ne reprendre aucun montant du jeu de démonstration dans le texte.
"""

MEDIA = "/media/pilotage-commercial-excel"

_CIRCUIT = """
<div class="table-wrap"><table class="stack-table">
    <thead><tr><th>Moment</th><th>Qui</th><th>Ce qui se passe</th></tr></thead>
    <tbody>
        <tr><td>Avant la visite</td><td>Commercial</td><td>Il choisit un client : ventes, devis à relancer, potentiel et actions ouvertes tiennent sur un écran. Il fixe l'objectif de la visite.</td></tr>
        <tr><td>Après la visite</td><td>Commercial</td><td>Trois points choisis dans des listes (l'enjeu du client, la réponse apportée, la solution proposée), puis l'action suivante et sa date.</td></tr>
        <tr><td>Le lundi</td><td>Commercial</td><td>Il colle son export ERP et envoie son fichier. Ses relevés restent en place.</td></tr>
        <tr><td>Le lundi</td><td>Responsable</td><td>Il réunit les fichiers dans un classeur maître, qui garde l'historique, puis vérifie les contrôles.</td></tr>
        <tr><td>Ensuite</td><td>Direction</td><td>Une page de synthèse, à enregistrer en PDF, sans nom de commercial.</td></tr>
    </tbody></table></div>
<p style="margin-top:1rem">Ce n'est pas un compte rendu de plus : chaque valeur se filtre, se compte et mène à une action chez le client.</p>"""


def _shot(name, alt, caption):
    return (f'<div style="min-width:0"><div class="pipeline-figure" style="padding:.6rem"><img src="{MEDIA}/{name}.webp" alt="{alt}" '
            f'loading="lazy" draggable="false" style="min-width:0"></div><p class="code-caption">{caption}</p></div>')


_VUES = (
    '<div class="two-col" style="align-items:start">'
    + _shot("vue-client", "Vue 360 client : indicateurs, chiffre d'affaires, besoins relevés et achats par famille, devis, prix concurrents et actions",
            "<strong>Le commercial</strong>, avant la visite : la vue 360 du client.")
    + _shot("synthese-direction", "Synthèse direction : indicateurs, chiffre d'affaires mensuel, besoins relevés et achats par famille",
            "<strong>La direction</strong>, le lundi : le haut de la page de synthèse.")
    + "</div><p class=\"code-caption\">Montants fictifs du jeu de démonstration, pas des résultats. Clients et concurrents inventés.</p>")

_REGLES = """
<p>Un tableau de bord n'est cru que si ses définitions sont écrites. La maquette contient un dictionnaire de <strong>23 règles métier</strong>,
chacune avec sa définition, sa formule, le champ source et le point à trancher : chiffre d'affaires retenu, avoirs, client actif ou perdu,
statut des devis, potentiel d'une famille manquante. Ce sont des hypothèses de départ, à valider par le métier avant tout chiffre réel.</p>
<p style="margin-top:1rem"><strong>Le piège évité :</strong> chaque lundi apporte un export complet. Additionner trois exports compterait le chiffre
d'affaires près de trois fois. Le classeur garde tout l'historique, mais ne retient que la dernière version de chaque facture et de chaque devis.</p>
<p style="margin-top:1rem"><strong>22 contrôles</strong> comparent chaque total à un second calcul. Si un écart apparaît, les vues ne doivent pas être montrées.</p>"""

_RGPD = """
<div class="table-wrap"><table class="stack-table">
    <thead><tr><th>Risque</th><th>Choix dans la maquette</th></tr></thead>
    <tbody>
        <tr><td>Des noms de contacts dans des fichiers qui circulent</td><td>Aucun contact, aucun téléphone : le client est une entreprise et un code.</td></tr>
        <tr><td>Un commentaire libre sur une personne</td><td>Pas de champ libre dans les relevés de visite : tout se choisit dans une liste.</td></tr>
        <tr><td>Une surveillance des commerciaux</td><td>Aucun classement, lecture par client et en total. Les salariés doivent être informés avant usage.</td></tr>
        <tr><td>Une donnée fausse renvoyée dans l'ERP</td><td>Exports en lecture seule, jamais d'écriture en retour.</td></tr>
        <tr><td>Un assistant IA branché sans cadre</td><td>Un dictionnaire décrit chaque colonne. L'usage d'un assistant reste à tester, puis à cadrer (RGPD, AI Act).</td></tr>
    </tbody></table></div>
<p style="margin-top:1rem">Avant la moindre donnée réelle : accord de l'informatique et du référent RGPD, et accès limité au classeur.</p>"""

PILOTAGE_COMMERCIAL = dict(
    slug="pilotage-commercial-excel",
    short="Pilotage commercial — relevés terrain sous Excel",
    kicker="Excel · Python · Règles métier · RGPD",
    badge="MAQUETTE, DONNÉES FICTIVES",
    title="Pilotage commercial sous Excel — du terrain à l'action suivante",
    title_html='Pilotage commercial : <span class="highlight">du terrain à l\'action suivante</span>',
    lead="Maquette pour la force de vente d'un distributeur industriel fictif : chaque commercial prépare ses visites et relève les besoins, "
         "les prix concurrents et les prévisions d'achat dans son classeur Excel. Le lundi, un classeur maître réunit tout, sans compter deux fois "
         "la même facture. Règles métier écrites, contrôles croisés, aucun nom de contact, rien d'écrit dans l'ERP.",
    kpis=[("2", "classeurs : commercial et responsable"), ("23", "règles métier écrites"), ("22", "contrôles croisés"),
          ("0", "macro, 0 nom de contact")],
    links=[("Voir les écrans", "#vues", True), ("Les règles métier", "#regles", False), ("RGPD", "#rgpd", False)],
    context=[
        "L'ERP sait ce que le client achète. Ce qu'il achète ailleurs, à quel prix et ce qu'il prévoit reste souvent dans la tête du commercial. "
        "La maquette recueille cette connaissance sans projet CRM, avec un outil que les équipes ont déjà : Excel.",
        "J'ai défini le circuit, les données à relever et les exigences de conformité. Les classeurs sont produits par des scripts Python "
        "écrits avec un assistant IA.",
        "<em>Données : tout est inventé (50 clients, 10 familles, ventes, devis, concurrents). Ce n'est pas une mission client.</em>",
    ],
    rh=[
        "<strong>Le métier d'abord</strong> : 20 ans de terrain B2B pour savoir ce qu'un commercial accepte de saisir, et ce qu'il ne saisira jamais.",
        "<strong>Un gain immédiat pour celui qui saisit</strong> : la vue client se met à jour dès qu'une ligne est complète.",
        "<strong>Des chiffres discutables avant d'être affichés</strong> : les définitions sont écrites, avec la question à trancher.",
        "<strong>Un statut honnête</strong> : une maquette, avec ce qui reste à essayer.",
    ],
    tech=[
        "Classeurs générés par <strong>Python</strong> : tableaux structurés, listes de choix, graphiques, feuilles de consultation verrouillées.",
        "<strong>Empilage daté</strong> des exports : la dernière version de chaque pièce est retenue, l'historique reste.",
        "<strong>Dernière remise</strong> par commercial : les anciennes lignes restent visibles, sans entrer dans les totaux.",
        "<strong>Formules seules</strong>, sans macro : rien à autoriser sur le poste.",
        "<strong>Contrôles croisés</strong> : chaque total est comparé à un second calcul, écart attendu zéro.",
    ],
    stages=[
        ("Sources", "source", ["Visite client", "Exports ERP : ventes, devis"]),
        ("Commercial", "ui", ["Tournée et 3 points", "Besoins, prix, prévisions", "Vue 360 client"]),
        ("Lundi", "ingest", ["Envoi du fichier"]),
        ("Classeur maître", "storage", ["Relevés empilés", "Exports empilés"]),
        ("Règles", "process", ["Dernière version retenue", "22 contrôles croisés"]),
        ("Lecture", "serve", ["Vue du lundi", "Synthèse direction"]),
    ],
    edges=[("s0n0", "s1n0", "", False), ("s0n0", "s1n1", "", False), ("s0n1", "s1n2", "", False),
           ("s1n1", "s1n2", "", False), ("s1n0", "s2n0", "", False), ("s1n1", "s2n0", "", False), ("s2n0", "s3n0", "", False),
           ("s2n0", "s3n1", "", False), ("s3n0", "s4n0", "", False), ("s3n1", "s4n0", "", False), ("s4n0", "s4n1", "", False),
           ("s4n1", "s5n0", "", False), ("s4n1", "s5n1", "", False)],
    band=("Excel sans macro · généré par Python · exports ERP en lecture seule · aucun nom de contact", "infra"),
    pipe_intro="Le circuit de la donnée, de la visite à la synthèse. Animez le flux ou cliquez une brique pour suivre ses dépendances.",
    steps=[
        "<strong>Préparer</strong> — le commercial choisit ses visites, un objectif pour chacune, et lit la vue 360 du client.",
        "<strong>Relever</strong> — besoins, prix concurrents, prévisions, retours de devis : une ligne, des listes de choix.",
        "<strong>Remettre</strong> — le lundi, il colle son export ERP et envoie son fichier.",
        "<strong>Réunir</strong> — le responsable empile les relevés et les exports ; la dernière version est retenue.",
        "<strong>Contrôler et lire</strong> — 22 contrôles, puis la vue du lundi et la synthèse d'une page.",
    ],
    langs_note="Classeurs Excel à formules, sans macro, produits par des scripts Python.",
    tags=["Excel", "Python", "ERP", "Règles métier", "Qualité de données", "RGPD", "Pilotage commercial", "Business Analysis"],
    stack=[
        ("Excel", "Saisie, vues 360, classeur maître, synthèse", "Partir de l'outil que les équipes utilisent déjà"),
        ("Python", "Génération des classeurs et des données fictives", "Une maquette reproductible, modifiable en relançant un script"),
        ("LibreOffice", "Recalcul et rendu des classeurs", "Vérifier les formules hors d'Excel"),
        ("Dictionnaire", "Règles métier et sens de chaque colonne", "Des définitions partagées avant les chiffres"),
    ],
    snippets=[],
    limits=[
        "Maquette sur données fictives : aucun utilisateur, aucun client, aucun gain mesuré.",
        "Calculs vérifiés avec LibreOffice. Restent à essayer : Excel sur poste, la saisie sur téléphone ou tablette, et un assistant IA sur les tableaux.",
        "La fusion du lundi se fait par copier-coller. Étape suivante : un import automatique avec Power Query.",
        "Délais, reliquats, litiges et prix spéciaux ne sont pas repris : ils se lisent dans l'ERP, pas dans une ressaisie.",
    ],
    custom_sections=[
        ("circuit", "Le circuit", "Une saisie sur la route, une lecture le lundi", _CIRCUIT),
        ("vues", "Les écrans", "Deux lectures des mêmes données", _VUES),
        ("regles", "Règles métier", "Écrire les définitions avant les graphiques", _REGLES),
        ("rgpd", "Conformité", "RGPD et IA : des choix faits dès la maquette", _RGPD),
    ],
    strengths=[
        "<strong>Une donnée qui mène à une action</strong> : trois points par visite, puis quoi faire et pour quand.",
        "<strong>Des chiffres vérifiables</strong> : 23 règles écrites, 22 contrôles croisés, aucun double compte entre exports.",
        "<strong>La conformité dès la conception</strong> : aucun contact, aucun champ libre dans les relevés de visite, aucun classement des commerciaux.",
        "<strong>Léger à essayer</strong> : Excel et des exports, sans macro ni connexion à l'ERP.",
    ],
)
