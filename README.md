[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25539483.svg)](https://doi.org/10.5281/zenodo.25539483)

# Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024–2026)

**Synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral en sciences humaines et sociales, éducation, gestion, droit et sciences de la santé non cliniques**

* **Auteur :** Benoit Plante (auteur indépendant ; R&D Pollinea)
* **Date de publication :** 22 décembre 2026 (Version `1.0`)
* **Statut :** Rapport méthodologique ouvert (non évalué par les pairs dans une revue traditionnelle)
* **Archive Zenodo (DOI toutes versions) :** [10.5281/zenodo.25539483](https://doi.org/10.5281/zenodo.25539483)
* **Archive Zenodo (DOI version 1.0) :** [10.5281/zenodo.25539484](https://doi.org/10.5281/zenodo.25539484) (https://zenodo.org/records/25539484)
* **Lecture web :** `https://academie.pollinea.app/recherche/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026`
* **Licence :** Creative Commons Attribution 4.0 International (`CC BY 4.0`)
* **Contact scientifique :** `benoit@benoitplante.com`

---

## Contenu du dépôt ouvert

| Fichier | Description |
|---|---|
| `Plante_2026_Fiabilite_LLM_Revue_Litterature_Analyse_Qualitative_v1.0.pdf` | Version PDF figée de l'article complet (avec Figures 1 à 3 intégrées) |
| `fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026.md` | Texte intégral en Markdown propre (Sections 0 à 8, 48 références APA 7) |
| `article.fr.mdx` | Version MDX avec métadonnées frontmatter pour Pollinea Académie |
| `meta.json` | Métadonnées structurées Highwire Press / JSON-LD |
| `CITATION.cff` | Métadonnées de citation standardisées (GitHub / Zenodo / DataCite) |
| `Sup1_Grille_Criblage_580_Notices.csv` | Décision individuelle et motif d'exclusion pour les 580 notices uniques |
| `Sup2_Tableau_Extraction_34_Etudes_APA.csv` | Grille d'extraction en 10 colonnes vérifiée sur texte intégral (34 études) |
| `Sup3_Journal_Methodologique_Complet.pdf` | Flux documentaire, tableaux complets, contradictions et 13 requêtes API exactes |
| `Sup4_Script_Collecte_Reproductible.py` | Script Python autonome (bibliothèque standard) reproduisant les 13 requêtes API |
| `Figures/` | Figures 1 à 3 en français (SVG vectoriel, PDF vectoriel, PNG haute résolution, JPG 300 dpi) |

> **Note sur les droits d'auteur :** Les 18 fichiers PDF sous abonnement consultés via accès authentifié de bibliothèque lors de l'audit sur texte intégral ne sont pas redistribués dans ce dépôt. Tous les identifiants DOI et HAL résolus sont fournis dans `Sup2_Tableau_Extraction_34_Etudes_APA.csv` et dans la section 8.

## Reproduire la collecte bibliographique

Le script `Sup4_Script_Collecte_Reproductible.py` ne requiert aucune dépendance externe (Python 3.9+ uniquement) :

```bash
python Sup4_Script_Collecte_Reproductible.py --output-dir ./reproduction_api
```

## Comment citer

Plante, B. (2026). *Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024–2026) : synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral* (Version 1.0) [Rapport méthodologique ouvert]. Pollinea Académie ; Zenodo. https://doi.org/10.5281/zenodo.25539484

## Critique ouverte et révisions

Tout signalement d'erreur factuelle ou méthodologique, commentaire critique ou réplication est bienvenu via les *Issues* de ce dépôt (https://github.com/benoit-plante/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026) ou par courriel à `benoit@benoitplante.com`.
