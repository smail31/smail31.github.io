# -*- coding: utf-8 -*-
"""Génère index.html et une page par SAÉ à partir des données ci-dessous.

Utilisation (depuis la racine du dépôt) :  py -3 _outils/generer_site.py
Le dossier _outils n'est pas publié par GitHub Pages (Jekyll ignore les dossiers qui commencent par « _ »).
Pour ajouter une SAÉ : ajouter un dictionnaire dans SAES, mettre ses images dans assets/img, relancer le script.
"""
import html
import os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PERSONNE = {
    "nom": "Smail Ouakli",
    "initiales": "SO",
    "formation": "BUT Informatique · IUT de Blagnac",
    "github": "https://github.com/smail31",
    # À compléter par Smail : adresse e-mail pro et LinkedIn (laissés vides = boutons masqués)
    "email": "",
    "linkedin": "",
}

COMPETENCES = [
    ("C1", "Réaliser", "Développer des applications informatiques", "#4f7cff"),
    ("C2", "Optimiser", "Appréhender et construire des algorithmes", "#8b5cf6"),
    ("C3", "Administrer", "Installer et gérer des systèmes et réseaux", "#0ea5e9"),
    ("C4", "Gérer", "Concevoir et exploiter des données", "#22c3a6"),
    ("C5", "Conduire", "Conduire un projet informatique", "#f59e0b"),
    ("C6", "Collaborer", "Travailler dans une équipe informatique", "#ef4444"),
]
COMP = {c[0]: c for c in COMPETENCES}

SEMESTRES = {"S1": "BUT 1 · Semestre 1", "S2": "BUT 1 · Semestre 2", "S3": "BUT 2 · Semestre 3"}

SAES = [
    {
        "id": "s3-01", "code": "SAÉ 3.01", "sem": "S3", "statut": "En cours",
        "titre": "Conception et développement d'une application",
        "accroche": "Site e-commerce Kopi-Kaat (PHP) et application JavaFX de visualisation d'algorithmes d'ordonnancement calculés en Python, menés en Scrum à 4.",
        "techs": ["Java 21", "JavaFX", "Maven", "Python", "PHP", "HTML/CSS", "SQL", "Git/GitHub", "Scrum", "UML"],
        "comps": ["C1", "C3", "C5", "C6"],
        "equipe": "Équipe 2B-12 de 4 étudiants · 2026-2027",
        "contexte": [
            "Projet de 2e année mené en équipe de quatre, en sprints Scrum avec réunions formalisées (ordre du jour, compte rendu, analyse de sprint). Il comporte deux volets :",
        ],
        "liste_contexte": [
            "<b>Volet web</b> : un site e-commerce pour <b>Kopi-Kaat</b>, une boutique de peluches, à partir de son cahier des charges (catalogue, panier, commande, compte client, back-office). L'équipe a aussi répondu à un appel d'offres.",
            "<b>Volet Java / Python</b> : visualiser et comparer plusieurs algorithmes d'ordonnancement de processus (FIFO, priorité, Round Robin). Un programme Python calcule l'ordonnancement et écrit des fichiers CSV ; une application JavaFX le paramètre, le lance et affiche les résultats.",
        ],
        "mission": "Livrer une application JavaFX exécutable (.jar) avec sa Javadoc et sa documentation technique, puis la défendre à l'oral ; en parallèle, construire les premières pages du site Kopi-Kaat.",
        "realisations": [
            "Partie « affichages généraux » de l'application JavaFX : vue <b>Processus Infos</b> (liste des processus, dates de soumission, de début et de fin, RAM, processeurs utilisés) avec choix de l'algorithme dans une liste déroulante.",
            "Vue <b>Métriques</b> : tableau (TableView) et graphique en barres (BarChart) comparant temps d'attente moyen, temps de réponse moyen et makespan pour chaque algorithme.",
            "Modèle Java <code>Metriques</code>, lecture du fichier <code>metriques.csv</code> et export de ce fichier côté Python, pour relier les deux programmes.",
            "Site Kopi-Kaat : en-tête, pied de page et gabarit commun (PHP inclus dans chaque page), et traitement de la connexion (mots de passe hachés, base de données à brancher).",
            "Animation de la réunion de sprint review de la semaine 48.",
        ],
        "images": [
            ("s301-metriques.webp", "Application JavaFX : comparaison des algorithmes (tableau + graphique) — ma partie"),
            ("s301-processus.webp", "Application JavaFX : détail d'un processus pour l'algorithme choisi — ma partie"),
            ("s301-kopikaat.webp", "Site Kopi-Kaat : catalogue (version de travail, images provisoires)"),
            ("s301-sep.webp", "Schéma d'enchaînement des pages du site Kopi-Kaat"),
        ],
        "acquis": ["Architecture MVC JavaFX (FXML + contrôleurs) et composants standards (TableView, BarChart, ComboBox)", "Faire communiquer deux programmes par fichiers (Java ↔ Python)", "Travail en sprints, réunions formalisées, suivi Git en équipe"],
        "progres": ["Travailler par branches et pull requests relues, comme demandé par les enseignants", "Finaliser la base de données du site et les tests du .jar"],
    },
    {
        "id": "s2-01", "code": "SAÉ 2.01 & 2.05", "sem": "S2", "statut": "Terminé",
        "titre": "Développement d'une application & gestion de projet",
        "accroche": "LiveTournois : application Java/JavaFX + Oracle de gestion de tournois e-sport, développée en équipe par versions successives (V0 → V2).",
        "techs": ["Java", "JavaFX", "Oracle SQL", "MVC", "Maven", "JUnit", "GitHub", "AsciiDoc", "UML"],
        "comps": ["C1", "C5"],
        "equipe": "Équipe de 3-4 étudiants avec chef de projet · 2026",
        "contexte": ["Faire évoluer une application existante, LiveTournois, qui gère des tournois e-sport (équipes, joueurs, jeux, staff, inscriptions). Le projet est mené avec les outils de gestion de projet de la SAÉ 2.05 : issues GitHub, diagramme de Gantt, versions livrées à date fixe."],
        "mission": "Livrer une V1 (CRUD équipes, joueurs, jeux) puis une V2 (inscriptions aux tournois, génération de PDF), avec documentation technique, documentation utilisateur et cahier de recette.",
        "realisations": [
            "Développement en binôme sur la V0, puis prise en charge de fonctionnalités de la V1.",
            "Prise en main de l'architecture MVC existante et correction de bugs.",
            "Rédaction de la documentation technique et du cahier de tests (AsciiDoc), Javadoc.",
            "Suivi du travail avec les issues et des commits réguliers sur GitHub.",
        ],
        "images": [
            ("s201-tournoi.webp", "Création d'un tournoi"),
            ("s201-gestion.webp", "Gestion des tournois et de leur staff"),
            ("s201-accueil.webp", "Fenêtre de connexion"),
        ],
        "acquis": ["Architecture MVC et accès à une base Oracle depuis JavaFX", "Livrer par versions avec documentation et recette", "Travail en équipe sur un dépôt Git commun"],
        "progres": ["Écrire plus de tests JUnit", "Compléter la Javadoc sur toutes les méthodes"],
    },
    {
        "id": "s2-02", "code": "SAÉ 2.02", "sem": "S2", "statut": "Terminé",
        "titre": "Exploration algorithmique d'un problème",
        "accroche": "Simulation de l'effondrement d'un tas de sable en Java : trois versions optimisées pour l'efficacité, la simplicité et la sobriété, puis analyse de codes d'autres étudiants.",
        "techs": ["Java", "JUnit", "Complexité (O)", "Joular", "Codacy"],
        "comps": ["C2"],
        "equipe": "SAÉ individuelle · 2026",
        "contexte": ["Un même problème (l'effondrement d'un tas de sable) à résoudre selon trois critères différents, puis un travail d'évaluateur : comparer et classer les algorithmes d'autres étudiants."],
        "mission": "Écrire trois versions de l'algorithme (efficacité, simplicité, sobriété numérique), puis rédiger un rapport d'analyse comparant des codes anonymes avec des outils de mesure.",
        "realisations": [
            "Conception, implémentation et tests des trois versions, seul.",
            "Tests JUnit complétés par mes propres cas limites (une seule ligne ou colonne, conservation du nombre de grains).",
            "Rapport d'analyse : résultats des tests, complexité, lignes de code, consommation d'énergie (Joular), puis classement argumenté par catégorie.",
        ],
        "images": [("s202-analyse.webp", "Extrait du rapport : résultats des tests et analyse de la complexité")],
        "acquis": ["Analyser un algorithme avec méthode et justifier un classement", "Mesurer la sobriété d'un programme"],
        "progres": ["Commenter la complexité directement dans le code"],
    },
    {
        "id": "s2-03", "code": "SAÉ 2.03", "sem": "S2", "statut": "Terminé",
        "titre": "Installation de services réseau",
        "accroche": "Administration d'un serveur Linux : site web Apache, MariaDB, phpMyAdmin, puis automatisation de la configuration avec Ansible.",
        "techs": ["Linux", "Apache", "MariaDB", "phpMyAdmin", "Ansible", "SSH", "Bash", "HTML/CSS"],
        "comps": ["C3"],
        "equipe": "Binôme · 2026",
        "contexte": ["Mettre en service, semaine après semaine, les services d'un serveur Linux pour un site de restaurant universitaire (site de démonstration pédagogique), avec un compte rendu à chaque étape."],
        "mission": "Créer les comptes, ouvrir les bons ports du pare-feu, déployer le site, la base de données et phpMyAdmin, puis automatiser le tout avec des playbooks Ansible.",
        "realisations": [
            "Configuration du serveur : comptes utilisateurs, droits, pare-feu.",
            "Déploiement du site web et connexion de MariaDB à phpMyAdmin.",
            "Écriture du playbook Ansible final (création de groupe, d'utilisateur, fichier généré depuis un modèle Jinja2) et vérification de l'idempotence.",
            "Revue croisée des sites, bases de données et comptes invités d'autres groupes.",
        ],
        "images": [("s203-accueil.webp", "Site déployé sur le serveur : page d'accueil"), ("s203-menu.webp", "Site déployé : menu de la semaine")],
        "acquis": ["Administrer un serveur Linux (comptes, services, pare-feu)", "Automatiser une configuration avec Ansible"],
        "progres": ["Sécuriser davantage (HTTPS, fail2ban)", "Versionner les playbooks"],
    },
    {
        "id": "s2-04", "code": "SAÉ 2.04", "sem": "S2", "statut": "Terminé",
        "titre": "Exploitation d'une base de données",
        "accroche": "Base SunBiz : rétro-conception, amélioration du schéma, requêtes SQL, puis tableau de bord commercial en Python (pandas, matplotlib).",
        "techs": ["SQL", "Python", "pandas", "matplotlib", "NumPy", "SciPy", "Jupyter"],
        "comps": ["C4"],
        "equipe": "Binôme · 2026",
        "contexte": ["Partir d'une base de données commerciale existante (SunBiz), la comprendre, l'améliorer, l'interroger, puis en tirer des indicateurs utiles à une direction commerciale."],
        "mission": "Trois livrables (rétro-conception, amélioration, requêtes) puis un tableau de bord de suivi mensuel de l'activité.",
        "realisations": [
            "Rétro-conception : schéma logique et schéma conceptuel retrouvés à partir de la base.",
            "Amélioration du schéma et écriture des requêtes SQL demandées.",
            "Tableau de bord dans un notebook Jupyter : chiffre d'affaires mensuel et sa tendance (régression linéaire), répartition par catégorie, par pays, par type de client, top produits, nombre de commandes.",
        ],
        "images": [("s204-dashboard-1.webp", "Tableau de bord : indicateurs clés et évolution du chiffre d'affaires"), ("s204-dashboard-2.webp", "Tableau de bord : chiffre d'affaires par catégorie, pays et produit")],
        "acquis": ["Lire et améliorer une base existante", "Transformer des données en indicateurs lisibles"],
        "progres": [],
    },
    {
        "id": "s2-06", "code": "SAÉ 2.06", "sem": "S2", "statut": "Terminé",
        "titre": "Organisation d'un travail d'équipe",
        "accroche": "Présentation de mon projet professionnel et de mes compétences de travail en équipe, et fiche de projet innovant.",
        "techs": ["Communication", "Projet professionnel"],
        "comps": ["C6"],
        "equipe": "Individuel et en groupe · 2026",
        "contexte": ["Prendre du recul sur sa façon de travailler en équipe et sur son projet professionnel."],
        "mission": "Présenter à l'oral son profil, son goût pour l'informatique, son projet d'études et ses compétences de travail en équipe.",
        "realisations": [
            "Présentation de mon parcours : premiers projets (robotique au collège, site web et Python au lycée).",
            "Projet d'études : BUT 2 puis BUT 3 à l'IUT de Blagnac, puis master ou école d'ingénieur.",
            "Domaines visés : développement d'applications et intelligence artificielle.",
        ],
        "images": [],
        "acquis": ["Savoir présenter son projet et ses qualités"],
        "progres": [],
    },
    {
        "id": "s1-01", "code": "SAÉ 1.01", "sem": "S1", "statut": "Terminé",
        "titre": "Implémentation d'un besoin client",
        "accroche": "Programme Java de gestion d'un concours de saut d'obstacles : saisie des résultats, calcul des pénalités et des temps compensés, podium.",
        "techs": ["Java", "BlueJ"],
        "comps": ["C1"],
        "equipe": "Groupe de 4 · 2025",
        "contexte": ["Première application complète : répondre au besoin d'un organisateur de concours hippique."],
        "mission": "Saisir les données de la course et les résultats de chaque manche, calculer les pénalités et afficher le classement.",
        "realisations": [
            "Toutes les fonctions de calcul : chutes, refus, pénalités de temps, manche.",
            "Programme principal qui relie les fonctions écrites par les sous-groupes.",
            "Programme livré dans les délais avec toutes les fonctionnalités demandées.",
        ],
        "images": [],
        "code_extrait": ("Application.java — répartition dans l'équipe (extrait du compte rendu)", "SMAIL : CALCULS : Main, Chute, Refus, Moins25, Penalite, Manche\nNATHAN : SAISIES : Main, CtrlE, MinE, NbB, TabTemps\nJULIEN : PODIUM : TopC, Doublon\nLUCA : AfficherTab, DOC, JEU D'ESSAIS, TRACE"),
        "acquis": ["Logique métier et calculs", "Intégrer le code de plusieurs personnes"],
        "progres": ["Partager le code avec Git plutôt que par e-mail", "Tester plus systématiquement"],
    },
    {
        "id": "s1-02", "code": "SAÉ 1.02", "sem": "S1", "statut": "Terminé",
        "titre": "Comparaison d'approches algorithmiques",
        "accroche": "Implémenter plusieurs algorithmes en Java, mesurer leurs performances et les comparer dans un tableau de synthèse.",
        "techs": ["Java", "Complexité", "Tableur"],
        "comps": ["C2"],
        "equipe": "Groupe · 2025",
        "contexte": ["Aborder la complexité des algorithmes de façon pratique, sur des données réelles (liste d'étudiants)."],
        "mission": "Implémenter plusieurs approches, compter les opérations et rédiger un document de comparaison.",
        "realisations": ["Implémentation de la recherche par dichotomie.", "Rédaction du bilan de comparaison et du tableau de synthèse."],
        "images": [],
        "acquis": ["Comparer objectivement des algorithmes"],
        "progres": ["Approfondir la notation O()"],
    },
    {
        "id": "s1-03", "code": "SAÉ 1.03", "sem": "S1", "statut": "Terminé",
        "titre": "Scripts Bash : projet Antivirus",
        "accroche": "Antivirus en Bash avec menu : recherche, comptage et marquage de fichiers infectés, script d'installation et liste de tests.",
        "techs": ["Bash", "Linux"],
        "comps": ["C3"],
        "equipe": "Binôme · 2025",
        "contexte": ["Écrire des scripts shell utiles sous Linux, puis évaluer le travail d'un autre groupe."],
        "mission": "Un antivirus en ligne de commande, paramétré par un fichier, avec un script qui prépare l'environnement de test.",
        "realisations": [
            "<code>setup.sh</code> : génère le fichier de paramètres, crée une arborescence de test (fichiers sains et infectés) et rend l'antivirus exécutable.",
            "<code>antiVirus.sh</code> : menu (recherche de virus, comptage, marquage « _VIRUS », affichage complet ou partiel d'un fichier).",
            "Gestion des erreurs (argument manquant, fichier absent ou vide) avec codes de retour, documentée dans une liste de tests.",
            "Évaluation du script d'un autre groupe.",
        ],
        "images": [("s103-tests.webp", "Liste des tests : cas d'erreur et résultats attendus")],
        "acquis": ["Écrire des scripts Bash robustes", "Documenter et tester un script"],
        "progres": [],
    },
    {
        "id": "s1-04", "code": "SAÉ 1.04", "sem": "S1", "statut": "Terminé",
        "titre": "Création d'une base de données",
        "accroche": "Modéliser une base relationnelle à partir d'un vrai bon de commande : dictionnaire de données, MCD, MLD et script SQL.",
        "techs": ["SQL", "MariaDB", "WinDesign", "MCD/MLD"],
        "comps": ["C4"],
        "equipe": "Binôme · 2025",
        "contexte": ["Analyser un bon de commande d'un site de vente par correspondance et en déduire la base de données."],
        "mission": "Trois livrables corrigés au fil de l'eau : dictionnaire de données, modèles conceptuel et logique, script de création SQL.",
        "realisations": ["Dictionnaire de données, MCD et MLD (co-responsable).", "Script SQL qui crée la base complète.", "Prise en compte des corrections entre les livrables."],
        "images": [("s104-dictionnaire.webp", "Extrait du dictionnaire de données")],
        "acquis": ["Méthode : dictionnaire → MCD → MLD → SQL", "Normalisation"],
        "progres": ["Requêtes plus complexes (jointures, agrégats)"],
    },
    {
        "id": "s1-05", "code": "SAÉ 1.05", "sem": "S1", "statut": "Terminé",
        "titre": "Recueil de besoins",
        "accroche": "Recueillir le besoin d'un vrai client (un centre bureautique) pour une application de suivi automatique des niveaux d'encre : personas, user flows, maquettes, vidéo.",
        "techs": ["Recueil de besoins", "Personas", "Maquettes", "User flows"],
        "comps": ["C5"],
        "equipe": "Groupe de 3 · 2025",
        "contexte": ["Le client suivait les niveaux d'encre de ses imprimantes à la main dans un fichier Excel, sans alerte automatique."],
        "mission": "Trouver un client réel, comprendre son besoin et rédiger un document de recueil des besoins, accompagné d'une vidéo de présentation.",
        "realisations": ["Présentation du client et de la problématique.", "Hiérarchisation des fonctionnalités.", "Mon persona, mon user flow et mes maquettes d'interface (liste des imprimantes, fiche imprimante)."],
        "images": [("s105-maquettes.webp", "Mes maquettes : liste des imprimantes et fiche imprimante"), ("s105-userflow.webp", "User flows du traitement des données")],
        "acquis": ["Écouter un client et reformuler son besoin", "Prioriser des fonctionnalités"],
        "progres": ["Mieux organiser la communication dans le groupe"],
    },
    {
        "id": "s1-06", "code": "SAÉ 1.06", "sem": "S1", "statut": "Terminé",
        "titre": "Environnement économique : l'entreprise FlySmart",
        "accroche": "Diriger une entreprise fictive de drones dans un jeu de gestion, puis présenter sa stratégie, ses résultats et son organisation à l'oral.",
        "techs": ["Stratégie", "Gestion", "Oral"],
        "comps": ["C6"],
        "equipe": "Groupe de 3 · 2025",
        "contexte": ["Découvrir le fonctionnement d'une entreprise en la dirigeant pendant une partie de jeu de gestion."],
        "mission": "Définir une stratégie (cible, positionnement, prix), réagir aux événements, puis présenter les performances financières, commerciales et RSE.",
        "realisations": ["Présentation des actions correctives : baisse des prix sous la moyenne du marché après un premier tour sans ventes.", "Participation à l'oral de bilan."],
        "images": [],
        "acquis": ["Comprendre les choix d'une entreprise", "S'adapter en cours de partie"],
        "progres": [],
    },
]


def e(t):
    return html.escape(t, quote=True)


def chips(lst, cls="chip"):
    return "".join(f'<span class="{cls}">{e(t)}</span>' for t in lst)


def head(titre, desc, prefix=""):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta name="theme-color" content="#0b1324">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%234f7cff'/%3E%3Ctext x='32' y='42' font-size='28' font-family='Arial' font-weight='700' fill='white' text-anchor='middle'%3ESO%3C/text%3E%3C/svg%3E">
</head>
<body>
<nav class="nav" aria-label="Navigation principale"><div class="wrap">
<a class="brand" href="{prefix}index.html"><span class="logo">{PERSONNE['initiales']}</span>{e(PERSONNE['nom'])}</a>
<button class="nav-toggle" aria-label="Ouvrir le menu" aria-expanded="false">&#9776;</button>
<ul>
<li><a href="{prefix}index.html#apropos">À propos</a></li>
<li><a href="{prefix}index.html#competences">Compétences</a></li>
<li><a href="{prefix}index.html#projets">Projets</a></li>
<li><a href="{prefix}index.html#parcours">Parcours</a></li>
<li><a href="{prefix}index.html#contact">Contact</a></li>
</ul></div></nav>
"""


def foot(prefix=""):
    return f"""<footer><div class="wrap">{e(PERSONNE['nom'])} · {e(PERSONNE['formation'])} · Portfolio mis à jour en décembre 2026</div></footer>
<script src="{prefix}assets/js/main.js"></script>
</body>
</html>
"""


def contact_buttons(dark=True):
    b = []
    if PERSONNE["email"]:
        b.append(f'<a class="btn btn-primary" href="mailto:{e(PERSONNE["email"])}">Me contacter par e-mail</a>')
    if PERSONNE["linkedin"]:
        b.append(f'<a class="btn btn-ghost" href="{e(PERSONNE["linkedin"])}" rel="noopener">LinkedIn</a>')
    b.append(f'<a class="btn {"btn-ghost" if b else "btn-primary"}" href="{e(PERSONNE["github"])}" rel="noopener">GitHub · smail31</a>')
    return "".join(b)


def carte(s):
    img = s["images"][0][0] if s["images"] else None
    thumb = f'<img src="assets/img/{img}" alt="" loading="lazy">' if img else f'<span class="ph">{e(s["code"].replace("SAÉ ", ""))}</span>'
    badge = '<span class="badge">En cours</span>' if s["statut"] == "En cours" else '<span class="badge done">Terminé</span>'
    comps = " ".join(s["comps"])
    return f"""<a class="card reveal" href="sae-{s['id']}.html" data-sem="{s['sem']}">
<div class="thumb">{thumb}</div>
<div class="content"><div class="meta"><span>{e(s['code'])} · {comps}</span>{badge}</div>
<h3>{e(s['titre'])}</h3><p>{e(s['accroche'])}</p>
<div class="chips">{chips(s['techs'][:4])}</div></div></a>"""


def page_index():
    vedette = SAES[0]
    nb_sae = sum(len(s["code"].split("&")) for s in SAES)
    comps_html = ""
    for code, nom, desc, col in COMPETENCES:
        liens = "".join(f'<a href="sae-{s["id"]}.html">{e(s["code"].replace("SAÉ ", ""))}</a>' for s in SAES if code in s["comps"])
        comps_html += f'<div class="comp reveal" style="--c:{col}"><span class="tag">{code}</span><h3>{nom}</h3><p>{desc}</p><div class="links">{liens}</div></div>'
    cartes = "".join(carte(s) for s in SAES[1:])
    imgs = "".join(f'<img src="assets/img/{f}" alt="{e(c)}">' for f, c in vedette["images"][:2])
    return head(f"{PERSONNE['nom']} — Étudiant en BUT Informatique, recherche de stage",
                "Portfolio de Smail Ouakli, étudiant en 2e année de BUT Informatique à l'IUT de Blagnac : projets (SAÉ), compétences, recherche de stage.") + f"""
<header class="hero"><div class="wrap">
<div>
<span class="eyebrow"><span class="dot"></span>Recherche de stage · BUT 2 (semestre 4)</span>
<h1>Smail Ouakli<br><span>Développeur en formation</span></h1>
<p class="lead">Étudiant en 2e année de BUT Informatique à l'IUT de Blagnac. J'aime transformer un besoin en application qui fonctionne : Java, JavaFX, Python, SQL et web.</p>
<div class="cta"><a class="btn btn-primary" href="#projets">Voir mes projets</a><a class="btn btn-ghost" href="#contact">Me contacter</a></div>
</div>
<aside class="hero-card" aria-label="En bref">
<h2>En bref</h2>
<div class="facts">
<div class="fact"><b>{nb_sae}</b><span>SAÉ réalisées ou en cours</span></div>
<div class="fact"><b>6</b><span>compétences BUT travaillées</span></div>
<div class="fact"><b>BUT 2</b><span>IUT de Blagnac</span></div>
<div class="fact"><b>4</b><span>membres dans mon équipe actuelle</span></div>
</div>
<div class="row">Java · JavaFX · Python · SQL · PHP · Linux · Git</div>
</aside>
</div></header>

<main>
<section class="block" id="apropos"><div class="wrap">
<div class="sec-head reveal"><span class="kicker">À propos</span><h2>Qui suis-je ?</h2></div>
<div class="about">
<div class="reveal">
<p>Je suis en <b>2e année de BUT Informatique</b> à l'IUT de Blagnac (Université Toulouse Jean Jaurès). Mon intérêt pour l'informatique a commencé tôt : robotique au collège, puis un premier site web et mes premiers programmes Python au lycée.</p>
<p>Ce que je préfère, c'est la <b>mise en pratique</b> : partir d'un besoin, concevoir, coder, tester et livrer. Mes projets de BUT m'ont fait travailler sur des applications Java/JavaFX, des bases de données, des serveurs Linux et des sites web, presque toujours <b>en équipe</b> et avec Git.</p>
<p>Je m'intéresse particulièrement au <b>développement d'applications</b> et à l'<b>intelligence artificielle</b>. Après le BUT, je vise un master ou une école d'ingénieur.</p>
</div>
<div class="panel reveal">
<h3>Ce que j'apporte à un stage</h3>
<ul class="checklist">
<li>Développement Java / JavaFX en architecture MVC</li>
<li>Bases de données relationnelles et SQL</li>
<li>Analyse de données en Python (pandas, matplotlib)</li>
<li>Habitude du travail en équipe : Git, issues, sprints</li>
<li>Rigueur : documentation, tests, livraison à date</li>
</ul>
</div>
</div>
</div></section>

<section class="block alt" id="competences"><div class="wrap">
<div class="sec-head reveal"><span class="kicker">Compétences</span><h2>Les 6 compétences du BUT, prouvées par mes projets</h2><p>Chaque compétence renvoie aux SAÉ où je l'ai mise en œuvre.</p></div>
<div class="comp-grid">{comps_html}</div>
<div class="stack" style="margin-top:28px">
<div class="panel reveal"><h3>Langages</h3><div class="chips">{chips(["Java", "Python", "SQL", "PHP", "HTML / CSS", "Bash"])}</div></div>
<div class="panel reveal"><h3>Frameworks &amp; libs</h3><div class="chips">{chips(["JavaFX", "JUnit", "Maven", "pandas", "matplotlib", "NumPy"])}</div></div>
<div class="panel reveal"><h3>Données &amp; système</h3><div class="chips">{chips(["Oracle", "MariaDB", "Linux", "Apache", "Ansible", "SSH"], "chip alt")}</div></div>
<div class="panel reveal"><h3>Méthodes &amp; outils</h3><div class="chips">{chips(["Git / GitHub", "Scrum", "UML / PlantUML", "MVC", "AsciiDoc", "Jupyter"], "chip alt")}</div></div>
</div>
</div></section>

<section class="block" id="projets"><div class="wrap">
<div class="sec-head reveal"><span class="kicker">Projets</span><h2>Mes SAÉ</h2><p>Les SAÉ (situations d'apprentissage et d'évaluation) sont les projets de mon BUT. Cliquez sur une carte pour voir le contexte, ce que j'ai fait et des captures.</p></div>
<article class="featured reveal">
<div class="media">{imgs}</div>
<div class="body">
<span class="badge">En cours · BUT 2</span>
<h3>{e(vedette['code'])} — {e(vedette['titre'])}</h3>
<p>{e(vedette['accroche'])}</p>
<p>Ma partie : les vues de comparaison des algorithmes (tableau + graphique) et le détail des processus en JavaFX, l'export des métriques côté Python, et la structure commune du site web.</p>
<div class="chips" style="margin:16px 0 22px">{chips(vedette['techs'][:7])}</div>
<a class="btn btn-primary" href="sae-{vedette['id']}.html">Voir le projet</a>
</div>
</article>
<div class="filters" role="group" aria-label="Filtrer par semestre">
<button data-filter="all" aria-pressed="true">Toutes</button>
<button data-filter="S2" aria-pressed="false">Semestre 2</button>
<button data-filter="S1" aria-pressed="false">Semestre 1</button>
</div>
<div class="sae-grid">{cartes}</div>
</div></section>

<section class="block alt" id="parcours"><div class="wrap">
<div class="sec-head reveal"><span class="kicker">Parcours</span><h2>Formation</h2></div>
<div class="timeline">
<div class="step now reveal"><div class="panel"><span class="when">2026 — 2027</span><h3>BUT Informatique — 2e année</h3><p>IUT de Blagnac · Projet de semestre 3 en équipe (application JavaFX/Python et site e-commerce), puis stage au semestre 4.</p></div></div>
<div class="step reveal"><div class="panel"><span class="when">2025 — 2026</span><h3>BUT Informatique — 1re année</h3><p>IUT de Blagnac · Développement Java, algorithmique, bases de données, administration Linux, gestion de projet : 12 SAÉ.</p></div></div>
<div class="step reveal"><div class="panel"><span class="when">Avant 2025</span><h3>Lycée</h3><p>Premiers projets : site web et programmes en Python. <!-- À compléter : nom du bac et du lycée --></p></div></div>
</div>
</div></section>

<section class="block" id="contact"><div class="wrap">
<div class="contact reveal">
<div><h2>Je cherche un stage</h2><p>Stage de 2e année de BUT Informatique (semestre 4), en développement d'applications. Je serai ravi d'échanger sur vos projets.</p></div>
<div class="cta">{contact_buttons()}</div>
</div>
</div></section>
</main>
""" + foot()


def page_sae(i, s):
    comps = "".join(f'<a href="index.html#competences" style="--c:{COMP[c][3]}"><b style="--c:{COMP[c][3]}">{c}</b>{COMP[c][1]} — {COMP[c][2]}</a>' for c in s["comps"])
    badge = '<span class="badge">En cours</span>' if s["statut"] == "En cours" else '<span class="badge done">Terminé</span>'
    ctx = "".join(f"<p>{p}</p>" for p in s["contexte"])
    if s.get("liste_contexte"):
        ctx += "<ul>" + "".join(f"<li>{x}</li>" for x in s["liste_contexte"]) + "</ul>"
    real = "".join(f"<li>{x}</li>" for x in s["realisations"])
    gal = ""
    if s["images"]:
        cls = "gallery one" if len(s["images"]) == 1 else "gallery"
        figs = "".join(f'<figure><img src="assets/img/{f}" alt="{e(c)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for f, c in s["images"])
        gal = f'<h2>En images</h2><div class="{cls}">{figs}</div><p class="note">Cliquez sur une image pour l\'agrandir.</p>'
    if s.get("code_extrait"):
        t, c = s["code_extrait"]
        gal += f'<h2>Extrait</h2><div class="panel"><h3 style="font-size:14px;color:var(--muted)">{e(t)}</h3><pre style="margin:0;white-space:pre-wrap;font-family:var(--mono);font-size:14px">{e(c)}</pre></div>'
    bilan = ""
    if s["acquis"] or s["progres"]:
        a = "".join(f"<li>{e(x)}</li>" for x in s["acquis"])
        p = "".join(f"<li>{e(x)}</li>" for x in s["progres"])
        bilan = '<h2>Bilan</h2><div class="two-col">'
        if a:
            bilan += f'<div class="panel"><h3>Ce que j\'ai appris</h3><ul>{a}</ul></div>'
        if p:
            bilan += f'<div class="panel"><h3>Ce que je veux améliorer</h3><ul>{p}</ul></div>'
        bilan += "</div>"
    prev = SAES[i - 1] if i > 0 else None
    nxt = SAES[i + 1] if i + 1 < len(SAES) else None
    pager = '<div class="pager">'
    pager += f'<a href="sae-{prev["id"]}.html"><small>← Précédente</small>{e(prev["code"])} — {e(prev["titre"])}</a>' if prev else "<span></span>"
    pager += f'<a href="sae-{nxt["id"]}.html" style="text-align:right"><small>Suivante →</small>{e(nxt["code"])} — {e(nxt["titre"])}</a>' if nxt else "<span></span>"
    pager += "</div>"
    return head(f"{s['code']} — {s['titre']} · {PERSONNE['nom']}", s["accroche"]) + f"""
<header class="page-hero"><div class="wrap">
<div class="crumbs"><a href="index.html">Accueil</a> / <a href="index.html#projets">Projets</a> / {e(s['code'])}</div>
<span class="code">{e(s['code'])} · {e(SEMESTRES[s['sem']])}</span>
<h1>{e(s['titre'])}</h1>
<p class="sub">{e(s['accroche'])}</p>
<div class="row">{badge}{chips(s['techs'])}</div>
</div></header>
<main class="wrap detail">
<div>
<h2>Contexte</h2>{ctx}
<h2>Mission</h2><p>{s['mission']}</p>
<h2>Ce que j'ai réalisé</h2><ul>{real}</ul>
{gal}
{bilan}
{pager}
</div>
<aside class="aside">
<div class="panel"><h3>Compétences BUT</h3><div class="comp-mini">{comps}</div></div>
<div class="panel"><h3>Équipe</h3><p style="margin:0">{e(s['equipe'])}</p></div>
<div class="panel"><h3>Technologies</h3><div class="chips">{chips(s['techs'])}</div></div>
<a class="btn btn-primary" href="index.html#projets" style="justify-content:center">← Toutes les SAÉ</a>
</aside>
</main>
""" + foot()


def ecrire(nom, contenu):
    with open(os.path.join(RACINE, nom), "w", encoding="utf-8", newline="\n") as f:
        f.write(contenu)


if __name__ == "__main__":
    ecrire("index.html", page_index())
    for i, s in enumerate(SAES):
        ecrire(f"sae-{s['id']}.html", page_sae(i, s))
    print(f"index.html + {len(SAES)} pages SAÉ générées")
