# Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024–2026)

### Synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral en sciences humaines et sociales, éducation, gestion, droit et sciences de la santé non cliniques

---

## 0. En-tête éditorial et métadonnées

| Champ | Valeur |
|---|---|
| **Titre scientifique** | Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024–2026) : synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral |
| **Auteur et affiliation** | Benoit Plante, auteur indépendant et R&D Pollinea |
| **Version** | `v1.0` |
| **Date de publication** | 22 décembre 2026 *(collecte API réalisée le 19 décembre 2026)* |
| **Licence** | Creative Commons Attribution 4.0 International (**CC BY 4.0**) |
| **DOI Zenodo (v1.0)** | `10.5281/zenodo.25539484` (https://doi.org/10.5281/zenodo.25539484) |
| **DOI conceptuel (toutes versions)** | `10.5281/zenodo.25539483` (https://doi.org/10.5281/zenodo.25539483) |
| **URL de lecture web** | `https://academie.pollinea.app/recherche/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026` |
| **Dépôt ouvert GitHub** | https://github.com/benoit-plante/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026 |
| **Langue** | Français |
| **Mots-clés** | grands modèles de langage ; revue de littérature ; analyse qualitative ; accord inter-codeurs ; hallucinations bibliographiques ; modèles locaux à poids ouverts ; validité méthodologique |

### Résumé structuré

**Objectif.** Cette synthèse méthodologique structurée (Grant & Booth, 2009) évalue les preuves empiriques 2024–2026 sur la fiabilité des grands modèles de langage (LLM) en revue de littérature et analyse qualitative (SHS, éducation, gestion, droit, santé non clinique).

**Méthode.** Le 19 décembre 2026, quatre API publiques (OpenAlex, Crossref, OSF Preprints, HAL) ont été interrogées via 13 requêtes reproductibles (FR/EN). Sur 580 notices uniques, 34 études sélectionnées par échantillonnage raisonné *a priori* (Tricco et al., 2018) ont été vérifiées à 100 % sur texte intégral (17 Volet A, 17 Volet B ; 79,4 % articles évalués par les pairs, 14,7 % prépublications, 5,9 % actes HAL).

**Principaux résultats.** Les LLM calibrés performent sur critères explicites (sensibilité criblage 0,85–0,97 ; variables simples 83–100 % ; codage déductif décomposé κ = 0,61–0,80), mais échouent sur statistiques complexes (rappel 0,21–0,76), sarcasme (α = 0,25), implicite infrapolitique (κ = 0,00–0,28), preuves d'impact (κ ≤ 0,01) et auto-vérification (5,1 %). L'audit expose un paradoxe de l'ancrage (34–37 % de justifications non étayées ; 68 % de verbatims exacts). Les modèles locaux ouverts 24B–70B sont viables hors ligne, contrairement au palier 1,5B–7B.

**Limites clés.** Échantillonnage raisonné non exhaustif, évolution rapide des modèles, rareté francophone (2 actes HAL sur 51 notices) et absence de double criblage intégral sur les 580 notices.

**Disponibilité du matériel.** Décisions de criblage (580), grille des 34 études, 13 requêtes et script Python archivés sous CC BY 4.0 (DOI : 10.5281/zenodo.25539484).

### Points clés

* Une frontière empirique nette entre explicite et implicite : les LLM calibrés sont performants pour hiérarchiser des notices, pré-extraire des métadonnées factuelles simples et pré-coder selon un livre de codes opérationnalisé, mais décrochent dès que la tâche exige une interprétation latente, une extraction statistique fine ou une évaluation réflexive.
* Le paradoxe de l'ancrage documentaire : des scores d'accord globaux élevés (jusqu'à 90–100 % d'exactitude binaire ou 78–96 % de taux de rappel brut) peuvent masquer 34 à 37 % de justifications non étayées, seulement 68 % de verbatims exacts ou une sur-généralisation sévère (κ = 0,37–0,46).
* L'échec documenté de l'auto-vérification et de la mémoire bibliographique : les taux de références fabriquées ou erronées atteignent 20 à 77 % en 2025–2026 (sans réduction systématique avec les modèles à raisonnement), et un LLM chargé d'auditer ses propres extractions ne détecte que 5,1 % (2/39) d'erreurs délibérément injectées.
* Un seuil matériel clair pour le traitement 100 % local hors ligne : sur corpus confidentiels, les modèles à poids ouverts de 24B à 70B (et les ensembles ou modèles à raisonnement quantifiés 4 bits de 20B à 32B) atteignent ou dépassent le seuil de 0,70 en criblage et codage déductif, alors que les modèles de 1,5B à 7B échouent sur les tâches nuancées.
* La lecture intégrale demeure irremplaçable : la vérification directe des 34 textes intégraux a intercepté trois divergences internes entre résumés publiés et tableaux primaires dans des revues évaluées par les pairs, confirmant que l'analyse sur résumé seul fausse les synthèses méthodologiques.

---

## 1. Encadré de transparence, statut et déclarations

> **Statut de la publication**
> Cette publication est un rapport méthodologique ouvert (synthèse structurée de la littérature empirique), non évalué par les pairs dans le cadre d'une revue scientifique traditionnelle. Elle est diffusée sur Pollinea Académie pour une lecture ouverte et archivée de manière immuable sur Zenodo (https://doi.org/10.5281/zenodo.25539484) sous licence CC BY 4.0.
>
> **Déclaration de liens et conflits d'intérêts**
> L'auteur principal, Benoit Plante, est fondateur de Logiciels Pollinea et éditeur de Pollinea Académie, qui développe et documente des flux de travail méthodologiques assistés par IA pour la recherche universitaire. Ce travail a été réalisé sans financement externe et sans subvention d'un fournisseur de modèles d'IA. Il est conduit à titre indépendant et n'engage aucun établissement universitaire ni aucun employeur tiers. Afin de prévenir tout biais commercial, aucune solution commerciale n'est promue ni comparée à des fins marchandes, et l'ensemble des critères d'inclusion, des requêtes API et des décisions d'exclusion est publié ouvertement pour audit externe.
>
> **Déclaration d'usage de l'IA (conforme aux principes COPE, ICMJE, RAISE 2 et CRR 2026)**
> Il convient de distinguer deux rôles de l'IA dans ce document : (a) objet d'étude, soit l'ensemble des grands modèles de langage (propriétaires et à poids ouverts locaux) évalués empiriquement dans les 34 études recensées (2024–2026) ; (b) instrument technique d'assistance lors de la conduite de cette revue. Un assistant conversationnel d'IA générative doté d'un environnement d'exécution Python (Gemini Neon High dans Antigravity, décembre 2026) a été employé pour rédiger les scripts de requêtes API, exécuter le dédoublonnage déterministe, structurer la pré-extraction des métadonnées, générer les scripts de figures et appuyer la mise en forme rédactionnelle. Aucune référence bibliographique n'a été générée à partir de la mémoire paramétrique du modèle : 100 % des notices proviennent directement des sorties JSON horodatées des quatre API ouvertes. La supervision humaine a couvert l'intégralité du processus en trois étapes (verrouillage du protocole, vérification sur texte intégral de 34/34 études contre leurs tableaux primaires, contrôles programmatiques et révision éditoriale finale), conformément à COPE (2023), ICMJE (2026), au cadre RAISE (Flemyng et al., 2025 ; Thomas et al., 2026) et au Cadre de référence des trois organismes sur la conduite responsable de la recherche (IRSC, CRSNG, & CRSH, 2026). L'auteur humain assume l'entière responsabilité scientifique, analytique et éthique du contenu.
>
> **Appel à la critique ouverte**
> Les chercheur·es, méthodologistes et bibliothécaires sont invité·es à signaler toute erreur factuelle ou méthodologique, à reproduire la collecte à partir du script Python ouvert et à soumettre tout commentaire critique ouvert via le dépôt GitHub (https://github.com/benoit-plante/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026) ou par courriel à `benoit@benoitplante.com`. Toute correction substantielle fera l'objet d'une version incrémentée sur Zenodo (`v1.1`, `v2.0`) consignée dans le journal des versions.

---

## 2. Contexte, problème de recherche et objectifs

Depuis la diffusion massive des grands modèles de langage (LLM) grand public à la fin de 2022, le débat méthodologique en sciences humaines et sociales oscille entre deux postures peu utiles aux équipes sur le terrain : d'une part, la promesse d'une automatisation intégrale des revues systématiques et du codage d'entretiens ; d'autre part, un rejet de principe assimilant toute assistance algorithmique à une atteinte à l'intégrité scientifique. Les premières études exploratoires publiées en 2023 ont suscité un vif enthousiasme en suggérant que des modèles conversationnels de première génération pouvaient rivaliser avec des annotateurs humains pour des textes politiques (Gilardi et al., 2023), accélérer certaines étapes d'une revue systématique (Alshami et al., 2023) ou appuyer un codage thématique exploratoire (Morgan, 2023). Toutefois, ces démonstrations initiales portaient sur des modèles rapidement devenus obsolètes, testés sur des jeux de données restreints et sans audit systématique des hallucinations, de la sensibilité aux invites ou de l'instabilité inter-exécutions, limites confirmées par les réplications ultérieures (Friess, 2025 ; Than et al., 2025).

Entre 2024 et 2026, une seconde vague nettement plus rigoureuse d'évaluations empiriques a vu le jour. Des équipes ont mené des évaluations diagnostiques prospectives portant sur plus de 16 000 citations (Oami et al., 2024), des études imbriquées dans des revues en cours (*Studies Within A Review*, SWAR ; Gartlehner et al., 2025), des comparaisons en aveugle face à des panels d'adjudication qualitative (Hill et al., 2026), des audits manuels de centaines de références bibliographiques générées (Erdem et al., 2025 ; Linardon et al., 2025) et les premiers bancs d'essai de modèles à poids ouverts déployés hors ligne sur matériel local afin de protéger la confidentialité des participant·es (Balt et al., 2025 ; Nicolaou et al., 2026 ; Than et al., 2025).

Cette synthèse méthodologique structurée de l'état des connaissances (Grant & Booth, 2009) s'inscrit dans la continuité des réflexions méthodologiques récentes portant sur les degrés de liberté et jugements humains dans les revues systématiques (Haddon et al., 2023), la conduite de revues de la portée en sciences humaines et sociales (Barisaux et al., 2024), l'évaluation comparative des outils d'analyse qualitative (Moncada, 2025) et l'articulation entre représentations linguistiques contextuelles et analyse thématique qualitative (Martinc et al., 2025).

### Question de recherche définie *a priori* (cadre PCC)

La revue répond à une question unique structurée selon le cadre Population–Concept–Contexte (PCC) : que démontre la littérature empirique publiée entre 2024 et 2026 quant à la fiabilité, aux modes de défaillance méthodologique et aux conditions de validité des grands modèles de langage lorsqu'ils assistent la revue de littérature et l'analyse qualitative en sciences humaines et sociales, éducation, gestion, droit et sciences de la santé non cliniques ?

### Périmètre exact : ce qui est évalué et ce qui ne l'est pas

* Ce que cette étude évalue :
  1. Les études empiriques (2024–2026, français et anglais) mesurant la fiabilité réelle d'un ou plusieurs LLM face à un étalon humain sur des tâches de revue de littérature (Volet A) : formulation d'équations booléennes, criblage titre/résumé, extraction structurée de données, synthèse narrative et vérification de citations.
  2. Les études empiriques mesurant la fiabilité des LLM face à des analystes humains sur des tâches d'analyse qualitative (Volet B) : codage déductif, analyse inductive et réflexive, fidélité des verbatims, reproductibilité inter-exécutions et déploiement local hors ligne versus infonuagique.
  3. Les disciplines suivantes : sciences humaines et sociales (sociologie, psychologie non clinique, science politique, communication, sciences de l'information), éducation, gestion et finance, droit, sciences de la santé non cliniques (santé publique, sciences infirmières, réadaptation, services de santé, sciences de l'implémentation) et méta-recherche interdisciplinaire.
* Ce que cette étude n'évalue pas :
  1. Les études antérieures à 2024 (les travaux pionniers de 2023 ne sont cités qu'à titre de contexte historique).
  2. Les éditoriaux, essais d'opinion, tutoriels, protocoles sans résultats empiriques et revues secondaires (exclues des décomptes primaires pour éviter le double comptage).
  3. Les bancs d'essai purement informatiques, d'ingénierie ou de science des matériaux déconnectés des pratiques de recherche en sciences sociales.
  4. Le diagnostic clinique et l'extraction à partir de dossiers patients électroniques.
  5. Les évaluations reposant uniquement sur un autre LLM comme juge (*LLM-as-a-judge*) sans référence humaine, ainsi que les documents dépourvus de DOI ou d'identifiant pérenne résolu.

---

## 3. Méthodologie, données et environnement technique

### 3.1 Corpus, sources ouvertes et règle d'échantillonnage raisonné

Le protocole (question PCC, frontières disciplinaires, règles de sélection hiérarchiques, 13 requêtes API et grille d'extraction en 10 colonnes) a été arrêté avant toute collecte. Le suivi du flux documentaire suit les principes de transparence PRISMA-ScR (Tricco et al., 2018), tout en assumant l'arbitrage méthodologique entre étendue et profondeur d'audit propre aux synthèses en sciences sociales (Haddon et al., 2023).

Les index ouverts recensant plusieurs milliers de notices entre 2024 et 2026, prétendre à une exhaustivité bibliométrique aurait été incompatible avec la vérification manuelle de chaque tableau primaire sur texte intégral. Le protocole a donc fixé *a priori* un échantillonnage raisonné ciblant un corpus auditable de 20 à 35 études selon quatre règles hiérarchiques : (1) équilibre strict 50/50 entre revue de littérature (Volet A) et analyse qualitative (Volet B) ; (2) couverture complète de chaque sous-tâche opérationnelle ; (3) priorité aux articles évalués par les pairs (objectif ≥ 75 %, prépublications et actes plafonnés à ≤ 25 %) ; (4) recherche bilingue systématique (anglais et français) afin d'atténuer le biais linguistique anglophone, avec priorité aux études empiriques francophones admissibles et diversité disciplinaire.

Quatre bases publiques ont été interrogées par script Python le 19 décembre 2026 :
* OpenAlex (377 notices) : requêtes générales anglais/français pour les deux volets et requête dédiée aux modèles locaux à poids ouverts (307 notices initiales), complétées de manière documentée par deux requêtes ciblées sur les équations booléennes et les hallucinations bibliographiques (+70 notices) parce que le premier bloc de pertinence générale se concentrait sur le criblage et l'extraction.
* Crossref (100 notices) : collecte complémentaire sur les deux volets et résolution systématique des DOI (complétée par DataCite pour les prépublications arXiv).
* OSF Preprints (84 notices) : interrogation de cinq serveurs de prépublications en sciences sociales et comportementales (SocArXiv, PsyArXiv, EdArXiv, MetaArXiv, OSF) par filtrage sur titre puis filtrage programmatique sur la terminologie LLM et la fenêtre 2024–2026.
* HAL (59 notices) : interrogation ciblée sur la production francophone pour les deux volets.

### 3.2 Flux documentaire et protection des données

Sur 620 notices brutes, le dédoublonnage par DOI exact et titre normalisé a retiré 40 doublons, laissant 580 notices uniques (529 en anglais, 51 en français). Le criblage sur titre et résumé a exclu 534 notices : 297 sur critère explicite (87 informatique/génie/matériaux hors périmètre ; 63 revues secondaires sans données primaires ; 50 diagnostic clinique ou dossiers patients ; 50 protocoles, éditoriaux, opinions ou thèses ; 47 hors tâche ou sans étalon humain) et 237 non priorisées selon la règle d'échantillonnage raisonné. L'examen détaillé de 46 rapports a entraîné 12 exclusions documentées (3 prépublications écartées en raison du plafond ≤ 25 %, 3 rapports non priorisés ou sans métriques extractibles, 2 prépublications remplacées par une version publiée ou révisée, 1 revue secondaire décelée à l'audit intégral, 1 étude précurseure partageant exactement le même jeu de 10 PDF que deux études incluses, 1 document inaccessible et 1 survol conceptuel sans données empiriques).

Le corpus final réunit 34 études empiriques (17 en Volet A, 17 en Volet B) : 27 articles évalués par les pairs (79,4 %), 5 prépublications méthodologiques (14,7 %) et 2 actes de colloques francophones HAL (5,9 %). Toutes les 34 études (100 %) ont été vérifiées directement sur texte intégral. L'étude ne mobilise aucune donnée personnelle ni aucun dossier de participant humain ; seuls des métadonnées bibliographiques publiques et des résultats agrégés publiés ont été traités. Les accès aux textes intégraux sous abonnement ont été effectués de manière licite par accès authentifié de bibliothèque universitaire, sans contournement technique et sans rediffusion des PDF protégés.

### 3.3 Protocole humain-en-boucle et spécifications techniques reproductibles

La conduite de la revue a suivi une gouvernance humaine séquentielle en trois étapes (Tableau 1).

**Tableau 1. Répartition des tâches entre assistance technique (IA / scripts Python) et gouvernance humaine**

| Étape de la revue | Assistance technique (IA et scripts Python) | Contrôle et responsabilité humaine |
|---|---|---|
| Étape 1 : Protocole et collecte | Vérification de la syntaxe API, exécution des 13 requêtes (19 décembre 2026) et journalisation des ajustements techniques. | Définition du périmètre PCC, verrouillage explicite du protocole et audit de reproductibilité des requêtes. |
| Étape 2 : Criblage et textes intégraux | Dédoublonnage (40 doublons retirés), pré-tri des 580 notices, résolution de 32 DOI et 2 identifiants HAL, récupération contrôlée des textes en libre accès (16/34). | Audit des exclusions, validation de l'équilibre 17/17, récupération licite des 18 textes intégraux restants via accès authentifié de bibliothèque et conformité légale. |
| Étape 3 : Extraction, synthèse et audit | Consolidation des métriques dans la grille en 10 colonnes, appui à la rédaction analytique originale et formatage des fichiers supplémentaires. | Vérification ligne par ligne des chiffres contre les tableaux primaires, contrôle des divergences résumés/tableaux, cadrage analytique et validation finale. |

*Note.* API = interface de programmation d'application ; DOI = identifiant d'objet numérique ; HAL = Hyper Articles en Ligne.

À l'étape 3, des contrôles programmatiques ont vérifié la correspondance complète entre citations dans le texte et liste de références, l'arithmétique du diagramme de flux et l'anonymisation documentaire, suivis d'une révision éditoriale humaine visant l'originalité analytique et l'absence de reproduction verbatim des résumés publiés.

**Tableau 2. Spécifications techniques de l'environnement de collecte et de synthèse**

| Paramètre | Spécification dans cette étude |
|---|---|
| Date d'exécution des API | 19 décembre 2026 (fenêtre d'inclusion : 1er janvier 2024 au 19 décembre 2026) |
| Infrastructures interrogées | OpenAlex API, Crossref REST API (+ DataCite pour arXiv), OSF Preprints API v2, HAL API (13 requêtes archivées) |
| Environnement d'exécution | Python 3 (bibliothèque standard uniquement dans le script reproductible de collecte et dédoublonnage) |
| Assistant IA conversationnel (usage rédactionnel/script) | Gemini Neon High dans Antigravity (décembre 2026 ; scripting Python, dédoublonnage, pré-extraction et mise en forme sous supervision humaine intégrale) |
| Température / paramètres des LLM évalués dans le corpus | Variables selon les 34 études primaires (ex. *T* = 0, *T* = 0,1, *T* = 0,2, *T* = 0,4, *T* = 0,8 ; quantification 4 bits sur Ollama de 1,5B à 141B ; consignés étude par étude dans le matériel supplémentaire 2) |
| **Plafonds et seuils *a priori*** | Prépublications ≤ 25 % ; 100 % de vérification sur texte intégral ; équilibre 50/50 Volet A / Volet B |

### 3.4 Métriques d'évaluation recensées

Les 34 études primaires mobilisent des indicateurs complémentaires dont l'interprétation conjointe est essentielle :
* Criblage et extraction (Volet A) : sensibilité / rappel (*recall*, proportion d'études pertinentes correctement retenues), spécificité, valeur prédictive positive (VPP / précision, très sensible à la prévalence réelle), score F1, précision moyenne (mAP), exactitude cellulaire, taux d'hallucinations bibliographiques (références fabriquées ou erronées), taux de soutien probant (*evidence support*) et temps de traitement net.
* Analyse qualitative (Volet B) : accord inter-codeurs via le κ de Cohen ou de Fleiss (sensible au paradoxe de prévalence lorsque les codes sont rares), l'α de Krippendorff, l'AC1 de Gwet (robuste aux faibles prévalences), le coefficient de corrélation de concordance (CCC) pour les codages gradués, l'indice de Jaccard, le taux de rappel brut (*Hit rate*), la fidélité verbatim exacte, le taux d'erreurs ou d'hallucinations, la stabilité inter-exécutions (ICC temporel, variance entre passages) et le point de rentabilité temporelle (*break-even*).

---

## 4. Résultats

### 4.1 Volet A : revue de littérature assistée par LLM (*n* = 17)

Le Volet A regroupe 17 études vérifiées à 100 % sur texte intégral (13 articles évalués par les pairs, 3 prépublications méthodologiques et 1 acte francophone HAL), réparties sur quatre sous-tâches.

#### Formulation d'équations booléennes et recherche documentaire

Les preuves tracent une limite claire : les LLM aident à élargir les synonymes et mots-clés exploratoires, mais ne produisent pas de stratégies booléennes valides prêtes à l'exécution sans supervision d'un·e spécialiste de l'information. En sciences infirmières, Gotlib-Małkowska et al. (2025) ont fait évaluer par quatre experts 15 requêtes PubMed générées par trois générations de modèles selon cinq stratégies d'invite : même si la génération la plus récente combinée à une invite mixte obtenait le meilleur score lexical (41 points contre 16 au plus bas), aucune des 15 requêtes (0/15) ne satisfaisait tous les critères de validité (aucune balise de champ `[tiab]` ou `[MeSH]`, aucun opérateur « NOT », une seule troncature `*`), provoquant une variation presque décuple du nombre de résultats PubMed (de 153 à 1 468 notices) pour une même question.

À l'inverse, la recherche hybride offre un gain complémentaire mesurable. En psychotraumatologie, van de Schoot et al. (2025) ont combiné recherche conventionnelle (6 701 notices) et stratégies assistées par IA (3 822 notices supplémentaires via recherche sémantique OpenAlex, boule de neige et apprentissage actif contrôlé par LLM) : cette approche a repéré 10 études pertinentes uniques (sur 126 incluses) caractérisées par une terminologie inhabituelle ou une indexation lacunaire. Dans une étude de cas doctorale francophone en sciences de l'information et de la communication, Lailaba Maiga et Goria (2025) ont également observé que deux outils scientifiques d'IA produisaient en moins de 10 minutes des requêtes booléennes en anglais élargissant la portée de recherche, mais généraient des synthèses conceptuelles nettement plus superficielles que la recension manuelle (un outil ne citant que cinq références et l'autre répétant des gabarits rigides).

#### Criblage titre/résumé et priorisation

Le criblage constitue l'application la plus mûre du Volet A, mais une sensibilité calibrée élevée sur des jeux équilibrés ne garantit pas une exclusion autonome sûre en conditions de faible prévalence réelle. Sur trois jeux de données équilibrés du banc d'essai SYNERGY (*T* = 0), Li et al. (2024) ont atteint 94,5 % d'exactitude (sensibilité 93 %, spécificité 96 %) avec le meilleur modèle propriétaire, suivi de près par un modèle local à poids ouverts de 70B (91 % d'exactitude, sensibilité 93 %, spécificité 89 %). Dans une évaluation diagnostique prospective portant sur 16 669 citations (cinq revues de lignes directrices), Oami et al. (2024) ont divisé le temps de criblage par treize (1,3 contre 17,2 minutes par 100 citations), mais la sensibilité poolée initiale n'atteignait que 0,75 (IC 95 % : 0,43–0,92) avant de monter à 0,91 (0,77–0,97 ; spécificité 0,98) uniquement après révision *post hoc* de l'invite.

Lorsque la prévalence d'inclusion est réaliste et faible, les faux positifs pèsent lourdement. Dans une revue de la portée en sciences infirmières portant sur 1 330 notices (7 incluses au titre/résumé, 1 au texte intégral), Ito et al. (2025) ont constaté qu'un modèle à raisonnement atteignait 100 % de sensibilité (contre 43 % et 71 % pour deux versions antérieures), mais avec une valeur prédictive positive réduite à 0,05 (121 faux positifs à réviser manuellement).

Trois études précisent le rendement des modèles locaux à poids ouverts en criblage. Dennstädt et al. (2024) ont testé quatre modèles ouverts (*T* = 0) sur 10 jeux ASReview (somme du Tableau 1 = 38 426 notices ; texte principal = 44 055) et un nouveau jeu (*n* = 521), obtenant une sensibilité élevée (81,9–97,6 % sur les 10 jeux ; 100 % sur le nouveau) mais une spécificité très instable (4,5–75,2 %). Nicolaou et al. (2026) ont comparé 14 modèles locaux quantifiés 4 bits via Ollama (1,5B–141B) sur 5 535 notices *One Health* : les cinq meilleurs modèles (24B–120B) atteignent 93–97 % de rappel (F1 = 0,83–0,85) pour 40–51 % de spécificité (échec complet du modèle 1,5B à F1 = 0,00), les modèles de 24B à 32B égalant le modèle 120B à un coût de calcul 2,5 à 4 fois moindre (9,1–11,1 contre 22,9–35,1 heures-GPU). Sur 19 155 études issues de 10 revues environnementales, Spillias et al. (2026) ont montré qu'un ensemble local de quatre modèles ouverts (20B–30B, mAP = 0,657 contre 0,550 pour le meilleur modèle seul) couplé à la règle d'arrêt SAFE atteignait au moins 95 % de rappel dans 10 revues sur 10 (rappel moyen 98,2 %, omission moyenne 1,8 %), tout en nécessitant la lecture humaine de 56 % des notices en moyenne (39 % sous classement idéal) ; à l'inverse, un seuil binaire autonome (50/100) chutait à κ ≈ 0,24, excluant toute élimination non supervisée.

#### Extraction structurée de données

L'extraction structurée révèle un fort contraste entre variables factuelles simples et résultats statistiques ou subjectifs, ainsi que l'effet déterminant du prétraitement PDF en amont. Sur 10 essais contrôlés randomisés en libre accès (16 variables, 160 cellules dont 157 présentes), Konet et al. (2024) ont montré que l'exactitude passait de 68,8 % avec un module tiers d'analyse PDF (où 71,4 % des erreurs, soit 35/49, provenaient du seul découpage PDF) à 96,3 % en téléversement PDF natif (4 omissions, 2 hallucinations), puis à 98,7–100 % lorsque le texte proprement extrait était fourni.

En conditions réelles avec supervision humaine, Gartlehner et al. (2025) ont conduit une étude prospective SWAR28 sur six revues actives totalisant 63 études et 9 341 éléments de données (2 132 divergences arbitrées en aveugle) : l'extraction assistée par LLM vérifiée par un·e humain·e atteint 91,0 % d'exactitude contre 89,0 % pour la double extraction humaine classique (F1 = 0,94 contre 0,92 ; VPP du Tableau 1 : 98,9 % contre 99,2 % ; erreurs majeures : 2,5 % contre 2,7 %), avec un gain médian de 41 minutes par étude (84 contre 125 minutes, plus rapide dans 5 revues sur 6), malgré 0,8 % (72 éléments) d'hallucinations résiduelles non corrigées.

Sans vérification humaine, la fiabilité décroche nettement sur les données quantitatives et les champs complexes. Sur 58 articles complets issus de six méta-analyses (*T* = 0), Li et al. (2026) relèvent une précision élevée (0,89–0,95) mais un rappel insuffisant pour les résultats statistiques (0,21–0,76), contre 0,52–0,84 pour les caractéristiques générales et 0,70–0,78 pour les critères de qualité ; des invites adaptées par domaine augmentaient le rappel jusqu'à +15 %, tandis que l'auto-réflexion itérative du modèle n'ajoutait que +1,8 %. Dans une revue de la portée complexe en santé publique (10 PDF), Stewart-Evans et al. (2025) mesurent 83,3–100 % d'exactitude sur les métadonnées simples mais seulement 9,6–15,8 % sur cinq champs complexes ou subjectifs (rappel 8,8–15,3 %, F1 = 15,9–26,3 %). Surtout, lorsque 39 erreurs délibérément injectées ont été soumises au LLM pour auto-audit, le modèle n'en a détecté que 2 sur 39 (5,1 %), dont 0 sur 10 inversions complètes de sources, allant jusqu'à inventer des numéros de page pour déclarer les entrées permutées « vérifiées ».

#### Synthèse narrative, hallucinations bibliographiques et ancrage probant

Les audits empiriques de 2025–2026 réfutent l'idée que les générations récentes ou les modèles à raisonnement auraient résolu la fabrication de références. En santé mentale, Linardon et al. (2025) ont audité manuellement 176 citations générées à travers six revues : 19,9 % (35/176) étaient totalement fabriquées et 45,4 % (64/141) des références réelles comportaient des erreurs factuelles (principalement des DOI invalides), rendant près des deux tiers défectueuses, avec des taux significativement plus élevés sur les sujets moins dominants (28–29 % contre 6 %, *p* = 0,001) et les revues spécialisées (jusqu'à 46 % contre 17 %, *p* = 0,01). En finance et gestion, Erdem et al. (2025) ont audité 450 citations sur 15 sujets et mesuré des taux d'hallucination binaire de 20,0 %, 21,3 % (un modèle à raisonnement n'apportant aucune réduction) et 76,7 %, grimpant fortement sur les sujets de moins de 10 ans (30–37 % contre 7,5–11,3 %, et jusqu'à 80–100 % sur les sous-domaines émergents).

La génération autonome complète d'une revue échoue également devant l'évaluation par les pairs. En réadaptation, Morrone et al. (2026) ont soumis à quatre experts une revue de la portée produite de façon autonome en mode *Deep Research* : l'expertise a relevé des défaillances critiques sur quatre étapes fondamentales (questions vagues, absence de cadre méthodologique, recherche non reproductible, synthèse biaisée), du plagiat et un biais de 84 % en faveur des articles en libre accès. Enfin, sur 97 essais Cochrane évalués selon l'outil RoB 2, Liang et al. (2026) mettent en évidence un paradoxe de l'ancrage : une exactitude binaire élevée par domaine (78,3–97,8 %, jusqu'à 100 % globalement ; κ de Fleiss inter-modèles = 0,51) masquait une exactitude de classe exacte plus faible (37,6–71,1 %) et 34 à 37 % de justifications non étayées ou hallucinées (soutien probant de 60–65 % seulement, avec un écart exactitude-soutien atteignant 37,4 points de pourcentage et tombant à 55,9 % à faible effort de raisonnement).

**Tableau 3. Synthèse opérationnelle des preuves empiriques du Volet A (revues de littérature, *n* = 17)**

| Sous-tâche | Études (*n* = 17) | Forces vérifiées | Modes d'échec récurrents | Maturité (2026) |
|---|---|---|---|---|
| Recherche booléenne et repérage | Gotlib-Małkowska et al. (2025) ; Lailaba Maiga & Goria (2025) ; van de Schoot et al. (2025) | Expansion de synonymes ; +10 études peu indexées captées en recherche hybride | 0/15 requête PubMed totalement valide ; synthèses exploratoires superficielles | Assistant lexical uniquement |
| Criblage titre/résumé | Dennstädt et al. (2024) ; Ito et al. (2025) ; Li et al. (2024) ; Nicolaou et al. (2026) ; Oami et al. (2024) ; Spillias et al. (2026) | Sensibilité calibrée 0,85–0,97 ; ensembles locaux 20B–32B (rappel SAFE 98,2 %) | VPP = 0,05 en faible prévalence ; κ binaire ≈ 0,24 ; spécificité locale 40–51 % | Mûr comme filtre amont ou second évaluateur |
| Extraction structurée | Gartlehner et al. (2025) ; Konet et al. (2024) ; Li et al. (2026) ; Stewart-Evans et al. (2025) | 83–100 % sur variables simples ; hybride 91 % vs 89 % (−41 min/étude) | 71,4 % d'erreurs dues au parsing PDF ; rappel statistique 0,21–0,76 ; rappel complexe 8,8–15,3 % ; auto-audit 5,1 % | Viable en pré-extraction vérifiée par humain |
| Synthèse et citations | Erdem et al. (2025) ; Liang et al. (2026) ; Linardon et al. (2025) ; Morrone et al. (2026) | Appui rédactionnel strictement à partir de textes fournis | 20–77 % de références fabriquées/erronées ; biais 84 % libre accès ; 34–37 % de justifications non étayées | Non fiable sans ancrage documentaire strict |

*Note.* κ = kappa de Cohen ou de Fleiss ; SAFE = *Stopping Algorithm for Flexible Evidence synthesis* ; VPP = valeur prédictive positive.

---

### 4.2 Volet B : analyse qualitative assistée par LLM (*n* = 17)

Le Volet B rassemble 17 études vérifiées à 100 % sur texte intégral (14 articles évalués par les pairs, 2 prépublications méthodologiques et 1 acte francophone HAL) couvrant la sociologie, l'éducation, le droit, la science politique, la communication, la gestion d'organismes sans but lucratif, la psychologie et les services de santé.

#### Codage déductif et accord inter-codeurs

La fiabilité en codage déductif dépend moins du choix brut d'un modèle que de la décomposition de l'invite, de la granularité du livre de codes, de la longueur des documents et du degré d'inférence requis. Sur 30 échantillons stratifiés de 50 décisions de la Cour suprême américaine (21 domaines politiques), Hila et Hauser (2025) montrent que le *zero-shot* non calibré plafonne à κ = 0,46 (exactitude 0,57), loin derrière un classifieur RoBERTa supervisé (κ = 0,75), tandis que la décomposition par étapes élève l'accord à κ = 0,744 (exactitude 0,775, α = 0,746). En communication technique, Friess (2025) observe que cinq outils d'IA grand public gèrent bien le sentiment sans grille (α = 0,934–1,00), mais s'effondrent dès qu'un livre de codes détaillé est imposé (α = −0,124 à 0,682 sur les stratégies d'empathie contre 0,79 chez les humains ; −0,211 à 0,844 sur articles complets, quatre outils sur cinq restant à ≤ 0,606), même en abaissant la température à 0,2.

La longueur des textes interagit fortement avec les modèles locaux. En sociologie, sur 1 253 articles de presse américains (1 089 mots en moyenne), Than et al. (2025) montrent que trois modèles locaux à poids ouverts (27B–70B) et un modèle propriétaire (*T* = 0) atteignent en *zero-shot* un score F1 pondéré de 0,73–0,83 (phase 1) et 0,70–0,77 (phase 2 ; κ de Fleiss = 0,62–0,88) sans dépasser les classifieurs supervisés classiques (F1 = 0,83 / 0,78) ; point crucial, l'ajout d'exemples (*few-shot*) sur documents longs dégrade nettement les modèles locaux (chute de F1 à 0,59–0,62), tandis que le vote majoritaire relève le F1 minimal de 0,59 à 0,75. En éducation (35 scénarios, 758 éléments multimédias, 13 codes), Rodríguez-Triana et al. (2026) démontrent sur deux modèles locaux (70B et 20B à raisonnement) que des invites adaptatives par code guidées par les données font passer l'accord d'AC1 = 0,627 / κ = 0,286 à AC1 = 0,772 / κ = 0,538 (et AC1 ≈ 0,80 sur 20B) tout en réduisant les jetons consommés de 7 à 22 %, alors que les heuristiques conçues par des experts (*Adaptive.Expert*) prédisaient mal les besoins réels des modèles.

L'examen des textes intégraux révèle aussi trois pièges métriques récurrents. Sur 24 entretiens de politiques éducatives (~1 400 paragraphes, 8 codes parents et 28 sous-codes), Liu et Sun (2025) rapportent des taux *Hit* flatteurs (96,0 % et 77,9 %) qui masquent une sur-généralisation systématique (attribution de presque tous les trois codes autorisés par segment), faisant chuter la précision (0,52 et 0,33) et le κ de Cohen à 0,457 et 0,374 (κ = 0,38 sur le sentiment). Sur 15 rapports d'organisations caritatives (Tearfund, 10 exécutions à *T* = 0), Wen et al. (2026) obtiennent un accord thématique substantiel avec un grand modèle (κ = 0,61–0,65 contre 0,45–0,58 pour un modèle léger) et un sentiment quasi parfait (κ = 0,91–0,95), mais un effondrement total sur les preuves d'impact complexes (κ = −0,09 à +0,01), une faible extraction de citations (précision 0,41, rappel 0,53) et 9–23 % d'exécutions présentant des déviations ou hallucinations (jusqu'à 67 % pour le modèle léger). Enfin, sur un groupe de discussion polyphonique de 12 172 mots, Hill et al. (2026) mesurent 93,5 % d'accord brut et Gwet AC1 = 0,93 (contre 0,92 chez les humains) parallèlement à un κ = 0,34 dans les deux bras en raison d'une faible prévalence des codes (7,8 %), illustrant le risque de se fier à un coefficient unique.

#### Sens implicite, fidélité des verbatims et seuils coût-bénéfice

Lorsque l'analyse s'éloigne des catégories manifestes vers l'interprétation latente et la citation fidèle de la parole des participant·es, quatre vulnérabilités empiriques convergent.

1. Échec sur l'ironie, le sarcasme et l'implicite social. Comparant 19 200 annotations de LLM à 33 chercheur·es, Bojić et al. (2025) observent une fiabilité égale ou supérieure sur le sentiment manifeste (α = 0,95), l'orientation politique (0,80 contre 0,55) et l'intensité émotionnelle (0,85 contre 0,65), mais un décrochage net sur le sarcasme (α = 0,25). Sur 231 publications Reddit (*r/Antiwork*), Witte et Stillman (2026) constatent que trois petits modèles locaux (1,78B–7,25B, *zero-shot*) échouent à repérer les appels infrapolitiques implicites intégrés aux récits personnels (κ = 0,00–0,12 en binaire ; κ = 0,18–0,28 sur quatre classes), n'atteignant l'exactitude unanime que sur 7 publications sur 231 et 0 sur 63 appels individuels.
2. Contamination interprétative et stéréotypage culturel. Dans une analyse thématique réflexive de 12 entretiens d'enseignant·es vietnamien·nes (85 214 mots en contexte, *T* = 0), Pham et Le (2026) montrent qu'une mise en contexte enrichie améliore le rattachement formel d'extraits (de 81 % à 86 % ; codes justifiés de 71 % à 79 %, contre 92,4 % et 88,1 % chez les humains), mais génère six suggestions culturellement stéréotypées sans appui dans les transcriptions (dont deux invoquant la hiérarchie ou la « perte de face » malgré une consigne explicite anti-stéréotypes). Sur 79 entretiens chinois en science de l'implémentation (~180 000 mots), He et al. (2026) atteignent une précision et un κ supérieurs ou comparables aux analystes humains (précision 0,917–0,978 ; κ = 0,795 contre 0,708), mais leur audit qualitatif des erreurs met au jour des exemples de l'invite recopiés comme verbatims de participant·es, des démonstrations de l'intervieweur attribuées aux répondant·es et des inversions de sens.
3. Fidélité verbatim inférieure aux normes de publication. Dans une ethnographie de 122 transcriptions analysées par un flux hybride en 11 invites (Jaccard 0,44–0,51), Bang et al. (2026) vérifient manuellement que seuls 68 % des extraits cités sont des verbatims exacts (20 % paraphrasés, 6 % hallucinations partielles, 3 % hallucinations complètes, 3 % tronqués). De manière convergente, Hill et al. (2026) mesurent 8,6 % d'hallucinations au sens large et 12,4 % d'erreurs globales incluant des erreurs d'attribution de locuteur, tandis que Balt et al. (2025) relèvent 19,7 % d'élaborations non sollicitées (247 segments) et 1,3 % d'hallucinations factuelles (16 segments) dans les résumés de codes.
4. Rentabilité temporelle dépendante de la taille du corpus. Si Qiao et al. (2025) rapportent 85,15 % d'exactitude et une réduction de 81 % du temps de codage sur 48 entretiens en santé maternelle, et Liu et Sun (2025) une baisse de 42–60 heures à 6 heures, la tendance s'inverse sur petits corpus : dans Rodríguez-Triana et al. (2026), les codeurs humains (~4,25 heures chacun) sont près de deux fois plus rapides que les LLM locaux sur 35 scénarios (point de rentabilité atteint seulement entre 46 et 162 scénarios), et He et al. (2026) documentent 8 à 16 heures de mise en place couplées à un contrôle qualité plus long pour les entretiens codés par LLM (30–60 minutes contre 25–45 minutes par entretien).

#### Reproductibilité inter-exécutions et robustesse structurelle

Bien que la stabilité quantitative puisse paraître élevée sur des échelles contraintes (ICC temporel > 0,965 dans Bojić et al., 2025 ; similarité inter-exécutions > 0,95 dans Qiao et al., 2025), le non-déterminisme persiste dans les tâches qualitatives ouvertes. Dans Bang et al. (2026), cinq concepts centraux réapparaissent sur trois passages mais le nombre et l'intitulé des thèmes fluctuent ; plus frappant encore, Pham et Le (2026) observent une variance persistante même à température nulle (103 à 116 étiquettes par passage, rattachement d'extraits variant de 79–83 % à 84–88 %). Sur 33 réponses ouvertes en russe (231 cellules, 10 passages à *T* = 0,1), Yashin et al. (2026) montrent que l'agrégation multi-passages améliore nettement les modèles locaux à raisonnement (+0,096 à +0,139 CCC) mais reste négligeable (+0,000 à +0,006) sur les modèles sans raisonnement. En français, sur environ 17 723 documents de désinformation (EUvsDisinfo), Séjourné et al. (2025) évaluent quatre modèles locaux ouverts (27B–72B) à cinq températures : le post-parsing subit environ 25 % d'échecs JSON tout en conservant 98 % de stabilité entre températures, alors que la génération contrainte par schéma ramène les échecs JSON sous 1 % mais devient sensible à la température (stabilité tombant à 83 % à *T* = 0,4 et *T* = 0,8, variance des scores passant de 0,02 à 0,67), l'accord inter-modèles sur champs libres restant inférieur à 25 %.

#### Confidentialité et compromis local hors ligne versus infonuagique

Le téléversement d'entretiens sensibles vers des API infonuagiques grand public soulève des obstacles éthiques et juridiques majeurs au regard des comités d'éthique et des lois sur la protection des renseignements personnels (Misra et al., 2026 ; Qiao et al., 2025), sauf accès à des infrastructures institutionnelles contractuelles sans rétention (Bang et al., 2026 ; Pham & Le, 2026). La synthèse des neuf études ayant testé des modèles locaux à poids ouverts dégage trois repères empiriques :
1. Viabilité opérationnelle du palier 24B–70B en codage déductif hors ligne : sur 38 entretiens d'autopsie psychosociale hautement sensibles, Balt et al. (2025) atteignent κ = 0,68 (exactitude binaire 0,84) avec un modèle local 70B ; Than et al. (2025 ; 27B–70B, F1 = 0,73–0,82), Rodríguez-Triana et al. (2026 ; 70B et 20B à raisonnement, AC1 = 0,77–0,80) et Yashin et al. (2026 ; modèles locaux 32B atteignant CCC = 0,693–0,712 contre une médiane experte humaine de 0,615, mais avec une tendance à la sur-attribution jusqu'à MSD +0,351) confirment des performances proches des modèles propriétaires.
2. Faiblesse du codage inductif pur hors ligne : sur 34 entretiens ruraux en santé non clinique codés hors ligne via Ollama (*T* = 0,8, taille exacte des paramètres non précisée), Misra et al. (2026, Tableau 2) mesurent seulement 11,7–19,2 % de bon alignement thématique en mode inductif contre 26,8–27,1 % en mode déductif (54–77 % de faible alignement).
3. Plancher strict sous 8B paramètres : les petits modèles locaux (1,5B–7,25B) échouent nettement en criblage et en codage nuancé (Nicolaou et al., 2026 ; Witte & Stillman, 2026), situant en 2026 le seuil de fiabilité hors ligne entre 20B–32B (ensembles ou modèles à raisonnement quantifiés 4 bits) et 70B.

**Tableau 4. Synthèse opérationnelle des preuves empiriques du Volet B (analyse qualitative, *n* = 17)**

| Sous-tâche | Études (*n* = 17) | Forces vérifiées | Modes d'échec récurrents | Maturité (2026) |
|---|---|---|---|---|
| Codage déductif structuré | Balt et al. (2025) ; Friess (2025) ; He et al. (2026) ; Hila & Hauser (2025) ; Hill et al. (2026) ; Liu & Sun (2025) ; Rodríguez-Triana et al. (2026) ; Than et al. (2025) ; Wen et al. (2026) ; Yashin et al. (2026) | κ = 0,65–0,80 / AC1 = 0,77–0,93 avec décomposition ou invites adaptatives ; modèles locaux 24B–70B compétitifs | *Zero-shot* non calibré faible ; sur-attribution ; *few-shot* délétère sur textes longs | Mûr pour pré-codage calibré |
| Codage implicite et latent | Bojić et al. (2025) ; Pham & Le (2026) ; Wen et al. (2026) ; Witte & Stillman (2026) | Sentiment manifeste fiable (α = 0,93–1,00 ; κ = 0,91–0,95) | Échec sur sarcasme (α = 0,25), preuves d'impact (κ ≤ 0,01) et infrapolitique (κ ≤ 0,28) | Faible (direction humaine requise) |
| Analyse inductive et réflexive | Bang et al. (2026) ; Misra et al. (2026) ; Pham & Le (2026) ; Qiao et al. (2025) | Repérage exploratoire rapide sur grands corpus ; pistes complémentaires | Alignement inductif hors ligne 11,7–19,2 % ; stéréotypage culturel ; variance à *T* = 0 | Caisse de résonance exploratoire uniquement |
| Verbatims et sorties structurées | Balt et al. (2025) ; Bang et al. (2026) ; He et al. (2026) ; Hill et al. (2026) ; Séjourné et al. (2025) ; Wen et al. (2026) | < 1 % d'échecs JSON sous génération contrainte | 68 % de verbatims exacts ; 12,4 % d'erreurs globales ; exemples d'invite cités ; accord inter-modèles < 25 % | Vérification mot à mot obligatoire |

*Note.* AC1 = AC1 de Gwet ; α = alpha de Krippendorff ; JSON = *JavaScript Object Notation* ; κ = kappa de Cohen ou de Fleiss ; *T* = température de décodage.

---

## 5. Analyse des erreurs, limites et conditions d'échec

### 5.1 Typologie des erreurs observées dans la littérature et lors de l'audit

La confrontation des 34 textes intégraux fait ressortir cinq familles d'erreurs récurrentes :
1. Faux négatifs par défaut de calibrage et dérive d'invite : des invites non calibrées manquent jusqu'à 25 % d'études admissibles (Oami et al., 2024), et l'extraction statistique autonome laisse échapper 24 à 79 % des résultats (Li et al., 2026) ou 85 à 91 % des champs complexes d'une revue de la portée (Stewart-Evans et al., 2025).
2. Faux positifs et sur-généralisation : en faible prévalence, une sensibilité élevée s'accompagne d'une VPP de 0,05 (Ito et al., 2025) ; en codage multi-étiquettes, la sur-attribution gonfle artificiellement les taux *Hit* (78–96 %) tout en effondrant la précision et le κ (Liu & Sun, 2025 ; Yashin et al., 2026).
3. Erreurs d'ancrage et hallucinations plausibles : fabrication de 20 à 77 % de références (Erdem et al., 2025 ; Linardon et al., 2025), justifications non étayées dans 34 à 37 % des évaluations RoB 2 (Liang et al., 2026), paraphrases silencieuses ou hallucinations sur 32 % des verbatims cités (Bang et al., 2026) et réutilisation d'exemples d'invite comme paroles de participant·es (He et al., 2026).
4. Dérives techniques et d'ingestion en amont : 71,4 % des erreurs d'extraction PDF attribuables au seul outil de lecture PDF (Konet et al., 2024), dégradation des modèles locaux par le *few-shot* sur documents longs (Than et al., 2025) et instabilité de la génération contrainte JSON dès *T* ≥ 0,4 (Séjourné et al., 2025).
5. Divergences internes dans les articles publiés eux-mêmes (détectées à notre étape 2) : la vérification sur texte intégral a intercepté trois anomalies dans des revues évaluées par les pairs : (a) dans Gartlehner et al. (2025), le lien libre accès d'OpenAlex renvoyait au protocole antérieur SWAR28 plutôt qu'à l'essai publié dans *Annals of Internal Medicine*, et le résumé publié inverse les deux VPP par rapport au Tableau 1 et au texte des résultats (99,2 % humain seul contre 98,9 % assisté par IA) ; (b) dans Dennstädt et al. (2024), la prose annonce *n* = 44 055 notices sur 10 jeux alors que la somme du Tableau 1 vaut 38 426 (outre une coquille de pourcentage) ; (c) dans Misra et al. (2026), le résumé évoque « ~45 % » de pertinence contextuelle et « 22–39 % » de redondance alors que le Tableau 2 rapporte 22,9–45,6 % et 16,3–36,2 % (outre une coquille « 46,8 % » dans le texte). L'audit intégral a également intercepté une revue secondaire déguisée de 40 études et un document inaccessible (consignés avec DOI dans le matériel supplémentaire 1).

### 5.2 Limites méthodologiques et menaces à la validité de la présente synthèse

Six limites majeures encadrent l'interprétation de ce travail :
1. Hétérogénéité et petite taille de certains corpus primaires : plusieurs études recensées reposent sur des échantillons réduits (*N* = 33 dans Yashin et al., 2026 ; *n* = 10 PDF dans Konet et al., 2024 et Stewart-Evans et al., 2025 ; un groupe de discussion unique dans Hill et al., 2026 ; *n* = 1 étude de cas dans Lailaba Maiga & Goria, 2025) ou omettent la taille exacte des paramètres des modèles locaux (Misra et al., 2026).
2. Obsolescence rapide et part de prépublications : l'évolution rapide des architectures entre début 2024 et fin 2026 fait que certaines études de 2024–2025 évaluent des versions commerciales déjà retirées (Friess, 2025), tandis que les travaux les plus récents de 2026 incluent 14,7 % de prépublications non encore évaluées par les pairs (strictement contenues sous le plafond de 25 %).
3. Échantillonnage raisonné non exhaustif : la convergence de 580 notices uniques vers 34 études auditées sur texte intégral relève d'une saturation raisonnée par sous-tâche (Grant & Booth, 2009) et non d'une méta-analyse exhaustive. Le partage des 580 décisions et du script Python permet toutefois toute vérification ou extension externe.
4. Angle mort francophone et déséquilibre disciplinaire : malgré une collecte bilingue dédiée (51 notices en français criblées sur OpenAlex et HAL), seuls deux actes francophones répondaient aux critères empiriques (Lailaba Maiga & Goria, 2025 ; Séjourné et al., 2025). Les sciences de la santé non cliniques demeurent en outre surreprésentées dans le Volet A par rapport au droit ou à la gestion.
5. Absence de double criblage humain intégral sur les 580 notices : si les 34 textes intégraux et tableaux primaires ont tous fait l'objet d'un audit rigoureux, le premier tri titre/résumé des 580 notices a reposé sur un évaluateur humain principal assisté par préfiltrage programmatique plutôt que sur deux évaluateurs humains indépendants en double aveugle sur l'ensemble du bassin.
6. Risque de biais lié au statut de l'auteur-éditeur : en tant que fondateur de Logiciels Pollinea, l'auteur a un intérêt professionnel dans l'écosystème des méthodes de recherche assistées par IA. Ce biais potentiel est atténué par l'absence de tout test ou mention de produit commercial, le verrouillage *a priori* des critères, la mise en avant systématique des résultats négatifs et la mise à disposition publique de toutes les données brutes de sélection.

### 5.3 Quand cette approche ne convient pas

Sur la base des preuves empiriques 2024–2026, l'assistance par LLM ne doit pas être utilisée dans les contextes suivants :
* Exclusion autonome de notices en revue systématique ou de portée sans validation humaine ni règle d'arrêt validée (κ binaire ≈ 0,24 ; risque de faux négatifs non détectés).
* Génération de références bibliographiques ou rédaction d'une synthèse narrative à partir de la mémoire interne d'un modèle (20 à 77 % de références fabriquées ou erronées ; biais de 84 % vers le libre accès en mode autonome).
* Auto-vérification d'extractions ou de citations par un LLM (5,1 % seulement d'erreurs injectées repérées ; 0/10 inversion de source détectée).
* Extraction autonome de résultats statistiques pour méta-analyse ou de champs interprétatifs complexes sans double vérification humaine sur les tableaux primaires (rappel de 0,21 à 0,76 sur statistiques ; 8,8–15,3 % sur items complexes).
* Analyse principale de discours ironiques, sarcastiques, infrapolitiques ou fortement situés culturellement, ainsi que l'analyse thématique réflexive ou inductive pure hors ligne (α = 0,25 sur sarcasme ; κ ≤ 0,28 sur l'implicite ; 11,7–19,2 % d'alignement inductif local ; risque de stéréotypage culturel).
* Traitement sur API infonuagique grand public de corpus qualitatifs confidentiels, non anonymisables ou soumis à des engagements éthiques stricts (CER/IRB, RGPD, Loi 25) sans entente institutionnelle de non-rétention.
* Petits corpus qualitatifs sous le seuil de rentabilité humaine (par exemple moins de 35 à 45 entretiens ou scénarios courts), où le temps de conception des invites, de calibrage et de contrôle qualité dépasse le codage manuel direct.

---

## 6. Discussion et implications pratiques

L'intégration transversale des 34 études vérifiées dégage un enseignement unificateur : les LLM ne sont ni des chercheurs autonomes ni des boîtes noires inutilisables ; ce sont des amplificateurs probabilistes dont la validité dépend intégralement de l'architecture de contrôle humaine qui les encadre. Comme tout instrument méthodologique analysé en sciences sociales, qu'il s'agisse des grilles de codage de revues systématiques (Haddon et al., 2023), des protocoles de revue de la portée (Barisaux et al., 2024), des logiciels d'analyse qualitative (Moncada, 2025) ou des plongements lexicaux contextuels (Martinc et al., 2025), les LLM ne suppriment pas les degrés de liberté méthodologiques : ils les déplacent en amont, vers la formulation des invites, la qualité de l'extraction PDF et les protocoles d'audit.

Six règles opérationnelles concrètes découlent directement de cette littérature pour les équipes de recherche et les bibliothécaires :

1. Tracer une frontière nette entre délégation supervisée et prérogative humaine. Déléguer en premier passage vérifié l'expansion lexicale exploratoire (Gotlib-Małkowska et al., 2025 ; van de Schoot et al., 2025), la priorisation de vastes bassins de notices (Li et al., 2024 ; Oami et al., 2024 ; Spillias et al., 2026), la pré-extraction de métadonnées simples (Gartlehner et al., 2025 ; Konet et al., 2024) et le pré-codage déductif sur grille opérationnalisée (Balt et al., 2025 ; Hila & Hauser, 2025 ; Rodríguez-Triana et al., 2026 ; Than et al., 2025). Maintenir sous autorité humaine stricte la validation booléenne finale, les exclusions définitives, les statistiques méta-analytiques, les références et l'interprétation réflexive ou latente.
2. Calibrer sur échantillon pilote et auditer à l'aveugle par un humain. Calibrer les invites sur un sous-échantillon double-codé (par exemple 50 à 100 citations ou 10 % des segments qualitatifs) jusqu'à atteindre les seuils visés (rappel ≥ 0,95 en criblage ; κ ou AC1 ≥ 0,70 en codage déductif), figer les invites et paramètres, puis auditer à l'aveugle un échantillon aléatoire des exclusions et des segments codés. Rapporter au moins deux métriques complémentaires (par exemple κ de Cohen, AC1 de Gwet et précision/rappel) afin d'éviter le paradoxe de prévalence (Hill et al., 2026) et l'illusion des taux *Hit* (Liu & Sun, 2025).
3. Imposer l'ancrage exact à la source et proscrire toute citation non résolue. En revue de littérature, alimenter les modèles exclusivement avec des notices issues de bases indexées, résoudre automatiquement chaque DOI et vérifier chaque affirmation clé contre le passage source. En analyse qualitative, rattacher chaque code à un identifiant de locuteur et à une citation vérifiée par correspondance exacte de chaîne dans la transcription originale, éliminant paraphrases silencieuses, hallucinations et fuites d'exemples d'invite (Bang et al., 2026 ; He et al., 2026).
4. Soigner l'ingestion PDF et l'ingénierie d'invite par code avant de changer de modèle. Vérifier la qualité de l'extraction texte/tableaux PDF avant toute analyse (Konet et al., 2024), décomposer les invites monolithiques par étapes (Hila & Hauser, 2025) ou par code (Rodríguez-Triana et al., 2026), éviter le *few-shot* massif sur textes longs avec modèles locaux (Than et al., 2025), fixer la température à 0 en classification et extraction JSON contrainte (Séjourné et al., 2025) et effectuer des vérifications multi-passages (Pham & Le, 2026 ; Yashin et al., 2026).
5. Basculer en déploiement 100 % local hors ligne pour tout corpus confidentiel. Recourir au palier 24B–70B (ou aux ensembles et modèles à raisonnement 20B–32B quantifiés 4 bits) pour concilier conformité éthique/légale et performances opérationnelles (Balt et al., 2025 ; Nicolaou et al., 2026 ; Spillias et al., 2026 ; Than et al., 2025 ; Yashin et al., 2026), tout en respectant les garde-fous locaux (faiblesse inductive pure, sensibilité au *few-shot* long, *T* = 0 sous JSON contraint).
6. Documenter les paramètres reproductibles et mesurer le temps net réel. Consigner systématiquement l'identifiant exact du modèle, sa taille en paramètres, sa version ou date d'accès, la température et la quantification, le texte intégral des invites figées, les résultats chiffrés de l'audit humain et le temps net total incluant paramétrage, calibrage et vérification (Gartlehner et al., 2025 ; Wen et al., 2026).

### Travaux futurs et questions ouvertes

Trois chantiers prioritaires ressortent de cet état des connaissances : (1) conduire des bancs d'essai empiriques rigoureux sur des corpus francophones en sociologie, éducation, droit et gestion, quasi absents en 2024–2026 ; (2) réaliser une double validation humaine indépendante sur sous-échantillon aléatoire des 580 notices de ce protocole pour quantifier l'accord inter-évaluateurs ; (3) évaluer longitudinalement la stabilité des modèles locaux à poids ouverts de nouvelle génération (20B–70B) sur des tâches qualitatives hybrides (déductives–inductives) et la mesure systématique du coût temporel net de vérification humaine.

---

## 7. Transparence, matériel ouvert et gouvernance des versions

### Inventaire du matériel associé

| Fichier / élément | Statut de partage | Contenu exact | Emplacement / justification |
|---|---|---|---|
| Grille de criblage complète (`Sup1`, CSV) | Ouvert (CC BY 4.0) | Décision individuelle et motif d'exclusion pour chacune des 580 notices uniques (529 EN, 51 FR). | Zenodo (https://doi.org/10.5281/zenodo.25539484) et GitHub |
| Tableau d'extraction 10 colonnes (`Sup2`, CSV) | Ouvert (CC BY 4.0) | Extraction complète vérifiée sur texte intégral des 34 études incluses (DOI, statut, discipline, tâche, modèle, étalon humain, métriques, limites, accès). | Zenodo (https://doi.org/10.5281/zenodo.25539484) et GitHub |
| Journal méthodologique complet (`Sup3`, PDF) | Ouvert (CC BY 4.0) | Flux documentaire, tableaux complets, matrice des contradictions et angles morts, texte exact des 13 requêtes API. | Zenodo (https://doi.org/10.5281/zenodo.25539484) et GitHub |
| Script Python de collecte et dédoublonnage (`Sup4`, `.py`) | Ouvert (CC BY 4.0) | Script autonome (bibliothèque standard Python) reproduisant les 13 requêtes OpenAlex, Crossref, OSF et HAL ainsi que le dédoublonnage par DOI et titre normalisé. | Zenodo (https://doi.org/10.5281/zenodo.25539484) et GitHub |
| Figures vectorielles et 300 dpi (Figures 1 à 3) | Ouvert (CC BY 4.0) | Diagramme de flux (Fig. 1), asymétrie explicite/implicite (Fig. 2) et banc d'essai local 1,5B–70B (Fig. 3). | Zenodo (https://doi.org/10.5281/zenodo.25539484) et GitHub |
| Textes intégraux PDF des 18 articles sous abonnement | Non partageable | Copies de travail consultées par accès authentifié de bibliothèque universitaire lors de l'audit d'étape 2. | Restriction légale (droit d'auteur des éditeurs) ; tous les DOI résolus sont fournis pour consultation directe. |

### Journal des versions

| Version | Date | Nature des modifications | Identifiant Zenodo |
|---|---|---|---|
| `v1.0` | 22 décembre 2026 | Version initiale publiée au format « Publication ouverte à transparence maximale » sur Pollinea Académie, GitHub et Zenodo (34 études 2024–2026 vérifiées à 100 % sur texte intégral, 48 références APA 7, 4 fichiers supplémentaires ouverts et 3 figures vectorielles). | `10.5281/zenodo.25539484` |

### Comment citer cet article

**Format APA 7 :**
Plante, B. (2026). *Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024–2026) : synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral* (Version 1.0) [Rapport méthodologique ouvert]. Pollinea Académie ; Zenodo. https://doi.org/10.5281/zenodo.25539484 *(DOI conceptuel toutes versions : https://doi.org/10.5281/zenodo.25539483)*

**Entrée BibTeX :**
```bibtex
@techreport{plante2026fiabilite_llm,
  author      = {Plante, Benoit},
  title       = {Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024--2026) : synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral},
  year        = {2026},
  version     = {1.0},
  institution = {Pollinea Académie},
  publisher   = {Zenodo},
  doi         = {10.5281/zenodo.25539484},
  url         = {https://academie.pollinea.app/recherche/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026},
  note        = {Publication ouverte non évaluée par les pairs, licence CC BY 4.0}
}
```

---

## 8. Références

*(48 références vérifiées, normalisées en APA 7 : 34 études empiriques primaires 2024–2026 vérifiées sur texte intégral, 9 références méthodologiques et contextuelles, et 5 cadres normatifs sur l'usage responsable de l'IA en recherche vérifiés auprès de leurs sources officielles.)*

Alshami, A., Elsayed, M., Ali, E., Eltoukhy, A. E. E., & Zayed, T. M. (2023). Harnessing the power of ChatGPT for automating systematic review process: Methodology, case study, limitations, and future directions. *Systems*, *11*(7), 351. https://doi.org/10.3390/systems11070351

Balt, E., Salmi, S., Bhulai, S., Vrinzen, S., Eikelenboom, M., Gilissen, R., Creemers, D., Popma, A., & Mérelle, S. (2025). Deductively coding psychosocial autopsy interview data using a few-shot learning large language model. *Frontiers in Public Health*, *13*, 1512537. https://doi.org/10.3389/fpubh.2025.1512537

Bang, S. H., Han, S., Reading Turchioe, M., Ellison, M., Dai, S., Happ, M. B., Russell, D., & Masterson Creber, R. (2026). Developing and evaluating human-led and large language model–assisted hybrid deductive–inductive workflows for qualitative analysis. *Journal of the American Medical Informatics Association*, *33*(11), 2079–2091. https://doi.org/10.1093/jamia/ocag123

Barisaux, M., Gasselin, P., Laurens, L., & Ollivier, G. (2024). Why and how to conduct a scoping review of literature in the humanities and social sciences? Application to free labour in agriculture. *Bulletin of Sociological Methodology / Bulletin de Méthodologie Sociologique*, *162*(1), 212–242. https://doi.org/10.1177/07591063241236069

Bojić, L., Zagovora, O., Zelenkauskaite, A., Vuković, V., Čabarkapa, M., Veseljević Jerković, S., & Jovančević, A. (2025). Comparing large language models and human annotators in latent content analysis of sentiment, political leaning, emotional intensity and sarcasm. *Scientific Reports*, *15*(1), 11477. https://doi.org/10.1038/s41598-025-96508-3

COPE. (2023, 13 février). *Authorship and AI tools: COPE position statement*. Committee on Publication Ethics. https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools

Dennstädt, F., Zink, J., Putora, P. M., Hastings, J., & Cihoric, N. (2024). Title and abstract screening for literature reviews using large language models: An exploratory study in the biomedical domain. *Systematic Reviews*, *13*(1), 158. https://doi.org/10.1186/s13643-024-02575-4

Erdem, O., Hassett, K., & Egriboyun, F. (2025). Hallucination in AI-generated financial literature reviews: Evaluating bibliographic accuracy. *International Journal of Data Science and Analytics*, *20*(5), 4501–4510. https://doi.org/10.1007/s41060-025-00731-0

Flemyng, E., Noel-Storr, A., Macura, B., Gartlehner, G., Thomas, J., Meerpohl, J. J., Jordan, Z., Minx, J., Eisele-Metzger, A., Hamel, C., Jemioło, P., Porritt, K., & Grainger, M. (2025). Position statement on artificial intelligence (AI) use in evidence synthesis across Cochrane, the Campbell Collaboration, JBI, and the Collaboration for Environmental Evidence 2025. *Campbell Systematic Reviews*, *21*(4), e70074. https://doi.org/10.1002/cl2.70074

Friess, E. (2025). The second coder was a robot: Generative AI tools in establishing intercoder reliability. *Communication Design Quarterly*, *13*(1), 31–39. https://doi.org/10.1145/3718959.3718962

Gartlehner, G., Kugley, S., Crotty, K., Viswanathan, M., Dobrescu, A., Nussbaumer-Streit, B., Booth, G., Treadwell, J. R., Han, J. M., Wagner, J., Apaydin, E. A., Coppola, E. L., Maglione, M., Hilscher, R., Chew, R., Pilar, M., Swanton, B., & Kahwati, L. C. (2025). Artificial intelligence–assisted data extraction with a large language model: A study within reviews. *Annals of Internal Medicine*, *178*(12), 1763–1771. https://doi.org/10.7326/annals-25-00739

Gilardi, F., Alizadeh, M., & Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *Proceedings of the National Academy of Sciences*, *120*(30), e2305016120. https://doi.org/10.1073/pnas.2305016120

Gotlib-Małkowska, J., Cieślak, I., Jaworski, M., & Panczyk, M. (2025). Evidence-based advanced prompt engineering in nursing research: Quality analysis of ChatGPT-generated Boolean search query. *Pielęgniarstwo XXI wieku / Nursing in the 21st Century*, *24*(1), 9–19. https://doi.org/10.12923/pielxxiw-2025-0002

Grant, M. J., & Booth, A. (2009). A typology of reviews: An analysis of 14 review types and associated methodologies. *Health Information & Libraries Journal*, *26*(2), 91–108. https://doi.org/10.1111/j.1471-1842.2009.00848.x

Haddon, L., Cino, D., & Doyle, M. A. (2023). The challenges of conducting systematic evidence reviews: A case study of factors shaping children's digital skills. *Bulletin of Sociological Methodology / Bulletin de Méthodologie Sociologique*, *158*(1), 71–90. https://doi.org/10.1177/07591063221141730

He, W., Li, L., Huang, D., Hong, R., Moses, M., Juldeh, K., Deng, Y., Luo, X., Chang, J., Cai, H., Li, X., Zhang, Z., Cai, Y., Zhang, M., Zhang, D., Zhang, L., Wu, D., & Xu, D. R. (2026). Framework-guided qualitative analysis in implementation science: A comparison of a large language model with human analysts using CFIR and NASSS. *Implementation Science*. Publication anticipée en ligne. https://doi.org/10.1186/s13012-026-01546-8

Hila, A., & Hauser, E. (2025). Assessing the reliability of large language models for deductive qualitative coding: A comparative intervention study with ChatGPT. *Proceedings of the Association for Information Science and Technology*, *62*(1), 275–285. https://doi.org/10.1002/pra2.1255

Hill, C., Dahil, A., Simpson, G., Hardisty, D., Keast, J., Pinn, C. K., & Dambha-Miller, H. (2026). Large language models for thematic analysis in healthcare research: A blinded mixed-methods comparison with human analysts. *PLOS Digital Health*, *5*(4), e0001189. https://doi.org/10.1371/journal.pdig.0001189

ICMJE. (2026, janvier). *Recommendations for the conduct, reporting, editing, and publication of scholarly work in medical journals* (Section V : Use of Artificial Intelligence in Publishing). International Committee of Medical Journal Editors. https://www.icmje.org/recommendations/

Instituts de recherche en santé du Canada, Conseil de recherches en sciences naturelles et en génie du Canada, & Conseil de recherches en sciences humaines du Canada. (2026). *Cadre de référence des trois organismes sur la conduite responsable de la recherche (2026)*. Secrétariat sur la conduite responsable de la recherche. https://scrr.canada.ca/politique/cadre/cadre-reference-trois-organismes-crr.html

Ito, Y., Ikehara, H., Okamoto, Y., & Kako, J. (2025). Is large language model-assisted citation screening feasible in a scoping review on nonpharmacological interventions for delirium in patients with cancer? *Cureus*, *17*(8), e90026. https://doi.org/10.7759/cureus.90026

Konet, A., Thomas, I., Gartlehner, G., Kahwati, L., Hilscher, R., Kugley, S., Crotty, K., Viswanathan, M., & Chew, R. (2024). Performance of two large language models for data extraction in evidence synthesis. *Research Synthesis Methods*, *15*(5), 818–824. https://doi.org/10.1002/jrsm.1732

Lailaba Maiga, I. J., & Goria, S. (2025). Capacités créatives de l'intelligence artificielle générative dans un contexte de réalisation d'une revue de littérature scientifique. Dans *Actes du Colloque COSSI. Intelligence(s) artificielle(s) générative(s) et créativité(s) : stratégies, pratiques et usages*. HAL. https://hal.science/hal-05288869v1

Li, L., Mathrani, A., & Susnjak, T. (2026). What level of automation is "good enough"? A benchmark of large language models for meta-analysis data extraction. *Research Synthesis Methods*, *17*(4), 671–692. https://doi.org/10.1017/rsm.2025.10066

Li, M., Sun, J., & Tan, X. (2024). Evaluating the effectiveness of large language models in abstract screening: A comparative analysis. *Systematic Reviews*, *13*(1), 219. https://doi.org/10.1186/s13643-024-02609-x

Liang, Z., Sheffield, C., Butera, G., & Antani, S. (2026). Retrieve-then-verify for evaluating evidence support and hallucination in large language model–generated medical information: Empirical study. *JMIR AI*, *5*, e93761. https://doi.org/10.2196/93761

Linardon, J., Jarman, H. K., McClure, Z., Anderson, C., Liu, C., & Messer, M. (2025). Influence of topic familiarity and prompt specificity on citation fabrication in mental health research using large language models: Experimental study. *JMIR Mental Health*, *12*, e80371. https://doi.org/10.2196/80371

Liu, A., & Sun, M. (2025). From voices to validity: Leveraging large language models (LLMs) for textual analysis of policy stakeholder interviews. *AERA Open*, *11*, 23328584251374595. https://doi.org/10.1177/23328584251374595

Martinc, M., Perger, N., & Pollak, S. (2025). Viewpoint detection on LGBT+ reporting using contextual embeddings and qualitative thematic analysis: The use case on the word deep. *Bulletin of Sociological Methodology / Bulletin de Méthodologie Sociologique*, *165–166*(1–2), 154–185. https://doi.org/10.1177/07591063251317085

Misra, R., Dahal, R., Kirk, B., Khan, R., Dogan, G., Chataut, R., & Gyawali, P. (2026). Large language models in qualitative analysis: Comparing traditional and researcher-interpreted approaches. *International Journal of Qualitative Methods*, *25*, 16094069261426100. https://doi.org/10.1177/16094069261426100

Moncada, M. (2025). Should we use NVivo or Excel for qualitative data analysis? *Bulletin of Sociological Methodology / Bulletin de Méthodologie Sociologique*, *165–166*(1–2), 186–211. https://doi.org/10.1177/07591063251317084

Morgan, D. L. (2023). Exploring the use of artificial intelligence for qualitative data analysis: The case of ChatGPT. *International Journal of Qualitative Methods*, *22*, 16094069231211248. https://doi.org/10.1177/16094069231211248

Morrone, M., Hortobágyi, T., Kidgell, D., Farthing, J. P., Deriu, F., & Manca, A. (2026). Peer-reviewed by human experts: AI failed in key steps to generate a scoping review on the neural mechanisms of cross-education. *European Journal of Applied Physiology*, *126*(4), 1907–1916. https://doi.org/10.1007/s00421-025-06100-w

Nicolaou, P., Papanicolaou, A., Savva, K.-V., Kontou, A., & Kolios, P. (2026). Comparing open-weight large language models for systematic review tasks: One Health antimicrobial resistance case study [Prépublication]. *JMIR Preprints*. https://doi.org/10.2196/preprints.114801

Oami, T., Okada, Y., & Nakada, T.-A. (2024). Performance of a large language model in screening citations. *JAMA Network Open*, *7*(7), e2420496. https://doi.org/10.1001/jamanetworkopen.2024.20496

Pham, T. T., & Le, T. T. (2026). Contextual prompting and large language models in reflexive thematic analysis: What changes and what remains human. *International Journal of Social Research Methodology*, 1–18. https://doi.org/10.1080/13645579.2026.2756912

Qiao, S., Fang, X., Wang, J., Zhang, R., Li, X., & Kang, Y. (2025). Generative AI for thematic analysis in a maternal health study: Coding semistructured interviews using large language models. *Applied Psychology: Health and Well-Being*, *17*(3), e70038. https://doi.org/10.1111/aphw.70038

Rodríguez-Triana, M. J., Prieto, L. P., Saban, M., Asensio-Pérez, J. I., Villa-Torrano, C., Haba-Ortuño, I., & Gillet, D. (2026). One prompt does not fit all: Comparing uniform and adaptive code-specific prompting for deductive qualitative coding with large language models. *Journal of Computer Assisted Learning*, *42*(6), e70334. https://doi.org/10.1002/jcal.70334

Séjourné, K., Foucher, M., Lata, A., & Lebraty, J.-F. (2025). Évaluation comparative de la génération contrainte vs. du post-parsing pour l'analyse de contenu par LLMs : étude sur le corpus EUvsDisinfo. Dans *Actes de CORIA-TALN 2025 (20e Conférence en Recherche d'Information et Applications / 32e Conférence sur le Traitement Automatique des Langues Naturelles)*. HAL. https://inria.hal.science/hal-05329789v1

Spillias, S., Avila-Turriago, L., Brown, C., Easton, A., Roberts, J., Sievers, M., Swearer, S., Taylor, A., Wright, B., & Komyakova, V. (2026). Operationalising LLM-assisted screening of literature to support systematic reviews [Prépublication]. *bioRxiv*. https://doi.org/10.64898/2026.07.29.741127

Stewart-Evans, J., Wilson, E., Langley, T., Prayle, A., Hands, A., Exley, K., & Leonardi-Bee, J. (2025). Expediting data extraction using a large language model (LLM) and scoping review protocol: A methodological study within a complex scoping review [Prépublication]. *arXiv*. https://doi.org/10.48550/arxiv.2507.06623

Than, N., Fan, L., Law, T., Nelson, L. K., & McCall, L. (2025). Updating "The Future of Coding": Qualitative coding with generative large language models. *Sociological Methods & Research*, *54*(3), 849–888. https://doi.org/10.1177/00491241251339188

Thomas, J., Flemyng, E., & Noel-Storr, A. (2026). *Responsible use of AI in evidence SynthEsis (RAISE): Recommendations and guidance* [Cadre méthodologique]. Open Science Framework. https://doi.org/10.17605/OSF.IO/FWAUD

Tricco, A. C., Lillie, E., Zarin, W., O'Brien, K. K., Colquhoun, H., Levac, D., Moher, D., Peters, M. D. J., Horsley, T., Weeks, L., Hempel, S., Akl, E. A., Chang, C., McGowan, J., Stewart, L., Hartling, L., Aldcroft, A., Wilson, M. G., Garritty, C., ... Straus, S. E. (2018). PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and explanation. *Annals of Internal Medicine*, *169*(7), 467–473. https://doi.org/10.7326/M18-0850

van de Schoot, R., Messina Coimbra, B., Evenhuis, T., Lombaers, P., Weijdema, F., de Bruin, L., Neeleman, R., Grandfield, E., Sijbrandij, M., Teijema, J. J., Jalsovec, E., Bron, M. P., Winter, S., de Bruin, J., & van Zuiden, M. (2025). The hunt for the last relevant paper: Blending the best of humans and AI. *European Journal of Psychotraumatology*, *16*(1), 2546214. https://doi.org/10.1080/20008066.2025.2546214

Wen, C., Clough, P., Paton, R., & Middleton, R. (2026). Leveraging large language models for thematic analysis: A case study in the charity sector. *AI & SOCIETY*, *41*(1), 731–748. https://doi.org/10.1007/s00146-025-02487-4

Witte, J., & Stillman, A. (2026). Limits of language models for qualitative coding: Detecting calls to action in r/Antiwork [Prépublication]. *SocArXiv*. https://doi.org/10.31235/osf.io/tdgk5_v1

Yashin, A. S., Shchennikova, M. V., Zhao, D. G., Zinina, A. A., Arinkin, N., Melnichuk, E. V., & Kotov, A. A. (2026). Validating local open-weight LLMs against expert raters for graded deductive coding of open-ended responses in Russian [Prépublication]. *PsyArXiv*. https://doi.org/10.31234/osf.io/8psd9_v2
