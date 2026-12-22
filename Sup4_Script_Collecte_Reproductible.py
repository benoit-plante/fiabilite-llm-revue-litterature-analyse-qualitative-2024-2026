#!/usr/bin/env python3
"""
Matériel supplémentaire 4 : Script reproductible de collecte multi-API et dédoublonnage
=======================================================================================

Publication associée (Version 1.0, Licence CC BY 4.0) :
Plante, B. (2026). Évaluer la fiabilité des grands modèles de langage pour la revue de littérature et l'analyse qualitative (2024–2026) : synthèse méthodologique structurée de 34 études empiriques vérifiées sur texte intégral.
Pollinea Académie ; Zenodo. https://doi.org/10.5281/zenodo.25539484
Dépôt ouvert : https://github.com/benoit-plante/fiabilite-llm-revue-litterature-analyse-qualitative-2024-2026

Objet
-----
Reproduit les 13 requêtes bibliographiques publiques exécutées le 19 décembre 2026
sur quatre infrastructures ouvertes :
  1. OpenAlex REST API (7 requêtes : OA-A-EN, OA-A-FR, OA-A-SEARCH, OA-A-HALLUC,
     OA-B-EN, OA-B-FR, OA-B-LOC)
  2. Crossref REST API (2 requêtes : CR-A, CR-B)
  3. OSF Preprints API v2 (2 requêtes sur 5 serveurs : OSF-A, OSF-B)
  4. HAL Open Archive API (2 requêtes francophones : HAL-A, HAL-B)

Suivies du dédoublonnage déterministe par DOI exact normalisé et titre normalisé.

Prérequis et exécution
----------------------
Python 3.9+ (bibliothèque standard uniquement, aucune dépendance externe).
  python Sup4_Script_Collecte_Reproductible.py --output-dir ./reproduction_api

Note : Les index bibliographiques évoluent quotidiennement ; une exécution ultérieure
au 19 décembre 2026 peut retourner des notices additionnelles par rapport à l'instantané
figé de 580 notices archivé dans Sup1_Grille_Criblage_580_Notices.csv.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

USER_AGENT = "MethodologicalReviewReproducibility/1.0 (Academic Research)"
YEAR_MIN = 2024
YEAR_MAX = 2026

LLM_TERM_RE = re.compile(
    r"\b(large language models?|llms?|chatgpt|gpt-?3\.?5|gpt-?4|claude|gemini|llama|mistral|generative ai|genai|grands? mod[eè]les? de langage|ia g[eé]n[eé]rative)\b",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# 1. Exact 13 Query Definitions (December 19, 2026 Protocol)
# ---------------------------------------------------------------------------

OPENALEX_QUERIES: list[dict[str, Any]] = [
    {
        "query_id": "OA-A-EN",
        "lang": "en",
        "filter": (
            'title_and_abstract.search:(("large language model" OR "large language models" '
            'OR "LLM" OR "LLMs" OR "generative AI") AND ("systematic review" OR "scoping review" '
            'OR "literature review" OR "title and abstract screening" OR "citation screening" '
            'OR "data extraction") AND ("accuracy" OR "sensitivity" OR "specificity" OR "recall" '
            'OR "precision" OR "reliability" OR "hallucination" OR "validation" OR "benchmark")),'
            "publication_year:2024-2026,language:en,type:article|preprint"
        ),
        "sort": None,
        "per_page": 100,
    },
    {
        "query_id": "OA-A-FR",
        "lang": "fr",
        "filter": (
            'title_and_abstract.search:(("grands modèles de langage" OR "grand modèle de langage" '
            'OR "LLM" OR "intelligence artificielle générative") AND ("revue de littérature" '
            'OR "revue systématique" OR "revue de la portée" OR "criblage" OR "extraction de données" '
            'OR "synthèse des connaissances") AND ("fiabilité" OR "exactitude" OR "sensibilité" '
            'OR "hallucination" OR "évaluation" OR "validation")),'
            "publication_year:2024-2026,language:fr,type:article|preprint"
        ),
        "sort": None,
        "per_page": 100,
    },
    {
        "query_id": "OA-A-SEARCH",
        "lang": "en",
        "filter": (
            'title_and_abstract.search:(("large language model" OR "large language models" '
            'OR "LLM" OR "ChatGPT") AND ("search strategy" OR "search strategies" '
            'OR "Boolean query" OR "Boolean queries") AND ("systematic review" '
            'OR "scoping review" OR "literature review")),'
            "publication_year:2024-2026,language:en,type:article"
        ),
        "sort": "cited_by_count:desc",
        "per_page": 35,
    },
    {
        "query_id": "OA-A-HALLUC",
        "lang": "en",
        "filter": (
            'title_and_abstract.search:(("large language model" OR "large language models" '
            'OR "LLM" OR "ChatGPT") AND ("literature review" OR "systematic review" '
            'OR "literature synthesis" OR "narrative synthesis") AND ("hallucinated references" '
            'OR "fabricated references" OR "citation accuracy" OR "reference accuracy" '
            'OR "hallucination rate")),'
            "publication_year:2024-2026,language:en,type:article"
        ),
        "sort": "cited_by_count:desc",
        "per_page": 35,
    },
    {
        "query_id": "OA-B-EN",
        "lang": "en",
        "filter": (
            'title_and_abstract.search:(("large language model" OR "large language models" '
            'OR "LLM" OR "LLMs" OR "generative AI") AND ("qualitative analysis" '
            'OR "qualitative coding" OR "thematic analysis" OR "content analysis" '
            'OR "grounded theory" OR "inductive coding" OR "deductive coding") '
            'AND ("inter-coder" OR "intercoder" OR "inter-rater" OR "kappa" OR "reliability" '
            'OR "agreement" OR "reproducibility" OR "validity" OR "privacy" OR "local")),'
            "publication_year:2024-2026,language:en,type:article|preprint"
        ),
        "sort": None,
        "per_page": 100,
    },
    {
        "query_id": "OA-B-FR",
        "lang": "fr",
        "filter": (
            'title_and_abstract.search:(("grands modèles de langage" OR "grand modèle de langage" '
            'OR "LLM" OR "intelligence artificielle générative") AND ("analyse qualitative" '
            'OR "codage qualitatif" OR "analyse thématique" OR "analyse de contenu" '
            'OR "théorisation ancrée") AND ("fiabilité" OR "accord inter-codeurs" '
            'OR "accord interjuges" OR "kappa" OR "reproductibilité" OR "validité" '
            'OR "confidentialité" OR "local")),'
            "publication_year:2024-2026,language:fr,type:article|preprint"
        ),
        "sort": None,
        "per_page": 100,
    },
    {
        "query_id": "OA-B-LOC",
        "lang": "en",
        "filter": (
            'title_and_abstract.search:(("open-source LLM" OR "open-weight" OR "local LLM" '
            'OR "locally hosted" OR "privacy-preserving") AND ("qualitative" '
            'OR "thematic analysis" OR "content analysis" OR "literature screening" '
            'OR "systematic review")),'
            "publication_year:2024-2026,language:en,type:article|preprint"
        ),
        "sort": None,
        "per_page": 100,
    },
]

HAL_QUERIES: list[dict[str, str]] = [
    {
        "query_id": "HAL-A",
        "q": (
            '(title_t:("grands modèles de langage" OR "grand modèle de langage" OR "LLM" '
            'OR "IA générative" OR "intelligence artificielle générative") OR '
            'abstract_t:("grands modèles de langage" OR "grand modèle de langage" OR "LLM" '
            'OR "IA générative" OR "intelligence artificielle générative")) AND '
            '(title_t:("revue de littérature" OR "revue systématique" OR "revue de la portée" '
            'OR "criblage" OR "extraction de données") OR abstract_t:("revue de littérature" '
            'OR "revue systématique" OR "revue de la portée" OR "criblage" '
            'OR "extraction de données")) AND publicationDateY_i:[2024 TO 2026]'
        ),
    },
    {
        "query_id": "HAL-B",
        "q": (
            '(title_t:("grands modèles de langage" OR "grand modèle de langage" OR "LLM" '
            'OR "IA générative" OR "intelligence artificielle générative") OR '
            'abstract_t:("grands modèles de langage" OR "grand modèle de langage" OR "LLM" '
            'OR "IA générative" OR "intelligence artificielle générative")) AND '
            '(title_t:("analyse qualitative" OR "codage qualitatif" OR "analyse thématique" '
            'OR "analyse de contenu") OR abstract_t:("analyse qualitative" '
            'OR "codage qualitatif" OR "analyse thématique" OR "analyse de contenu")) '
            "AND publicationDateY_i:[2024 TO 2026]"
        ),
    },
]

CROSSREF_QUERIES: list[dict[str, str]] = [
    {
        "query_id": "CR-A",
        "query": "large language models systematic review screening data extraction reliability hallucination",
    },
    {
        "query_id": "CR-B",
        "query": "large language models qualitative coding thematic analysis intercoder reliability kappa",
    },
]

OSF_PROVIDERS = ["socarxiv", "psyarxiv", "edarxiv", "metaarxiv", "osf"]
OSF_QUERIES: list[dict[str, Any]] = [
    {"query_id": "OSF-A", "title_terms": ["systematic review", "literature review", "screening"]},
    {"query_id": "OSF-B", "title_terms": ["qualitative", "thematic analysis", "content analysis"]},
]

# ---------------------------------------------------------------------------
# 2. HTTP & Normalization Helpers
# ---------------------------------------------------------------------------


def fetch_json(url: str, pause: float = 0.25) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    time.sleep(pause)
    return data


def normalize_doi(doi: str | None) -> str:
    if not doi:
        return ""
    d = doi.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.strip()


def normalize_title(title: str | None) -> str:
    if not title:
        return ""
    t = re.sub(r"<[^>]+>", " ", title.lower())
    t = re.sub(r"[^a-z0-9à-ÿ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def rebuild_openalex_abstract(inv_idx: dict[str, list[int]] | None) -> str:
    if not inv_idx:
        return ""
    positions: dict[int, str] = {}
    for token, locs in inv_idx.items():
        for pos in locs:
            positions[pos] = token
    return " ".join(positions[i] for i in sorted(positions))


# ---------------------------------------------------------------------------
# 3. API Collectors
# ---------------------------------------------------------------------------


def collect_openalex() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for q in OPENALEX_QUERIES:
        params: dict[str, Any] = {"filter": q["filter"], "per-page": q["per_page"]}
        if q["sort"]:
            params["sort"] = q["sort"]
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        data = fetch_json(url)
        for w in data.get("results", []):
            src = (w.get("primary_location") or {}).get("source") or {}
            authors = [a["author"]["display_name"] for a in w.get("authorships", []) if a.get("author")]
            records.append(
                {
                    "source_api": "OpenAlex",
                    "query_id": q["query_id"],
                    "year": w.get("publication_year") or "",
                    "lang": q["lang"],
                    "title": (w.get("title") or "").strip(),
                    "authors": "; ".join(authors),
                    "venue": src.get("display_name") or "",
                    "doi": normalize_doi(w.get("doi")),
                    "url": w.get("doi") or w.get("id") or "",
                    "abstract": rebuild_openalex_abstract(w.get("abstract_inverted_index")),
                }
            )
    return records


def collect_crossref() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for q in CROSSREF_QUERIES:
        params = {
            "filter": "type:journal-article,type:posted-content,from-pub-date:2024-01-01,until-pub-date:2026-12-31",
            "query.bibliographic": q["query"],
            "rows": 50,
        }
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
        data = fetch_json(url)
        for item in data.get("message", {}).get("items", []):
            title = (item.get("title") or [""])[0].strip()
            authors = [
                f"{a.get('family', '')} {a.get('given', '')}".strip()
                for a in item.get("author", [])
            ]
            issued = (item.get("issued") or {}).get("date-parts", [[""]])[0][0]
            records.append(
                {
                    "source_api": "Crossref",
                    "query_id": q["query_id"],
                    "year": issued or "",
                    "lang": "en",
                    "title": title,
                    "authors": "; ".join(authors),
                    "venue": (item.get("container-title") or [""])[0],
                    "doi": normalize_doi(item.get("DOI")),
                    "url": item.get("URL") or "",
                    "abstract": re.sub(r"<[^>]+>", " ", item.get("abstract") or "").strip(),
                }
            )
    return records


def collect_hal() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for q in HAL_QUERIES:
        params = {
            "q": q["q"],
            "fl": "halId_s,title_s,abstract_s,authFullName_s,publicationDateY_i,doiId_s,uri_s,journalTitle_s,conferenceTitle_s",
            "rows": 100,
            "wt": "json",
        }
        url = "https://api.archives-ouvertes.fr/search/?" + urllib.parse.urlencode(params)
        data = fetch_json(url)
        for doc in data.get("response", {}).get("docs", []):
            title = (doc.get("title_s") or [""])[0].strip()
            abstract = (doc.get("abstract_s") or [""])[0].strip()
            venue = doc.get("journalTitle_s") or doc.get("conferenceTitle_s") or "HAL"
            records.append(
                {
                    "source_api": "HAL",
                    "query_id": q["query_id"],
                    "year": doc.get("publicationDateY_i") or "",
                    "lang": "fr",
                    "title": title,
                    "authors": "; ".join(doc.get("authFullName_s") or []),
                    "venue": venue,
                    "doi": normalize_doi(doc.get("doiId_s")),
                    "url": doc.get("uri_s") or "",
                    "abstract": abstract,
                }
            )
    return records


def collect_osf() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for q in OSF_QUERIES:
        seen_ids: set[str] = set()
        for provider in OSF_PROVIDERS:
            for term in q["title_terms"]:
                params = {
                    "filter[provider]": provider,
                    "filter[title]": term,
                    "page[size]": 25,
                }
                url = "https://api.osf.io/v2/preprints/?" + urllib.parse.urlencode(params)
                try:
                    data = fetch_json(url)
                except Exception:
                    continue
                for item in data.get("data", []):
                    pid = item.get("id", "")
                    if pid in seen_ids:
                        continue
                    attrs = item.get("attributes", {})
                    date_str = (attrs.get("date_published") or attrs.get("date_created") or "")[:4]
                    if not date_str.isdigit() or not (YEAR_MIN <= int(date_str) <= YEAR_MAX):
                        continue
                    title = (attrs.get("title") or "").strip()
                    desc = (attrs.get("description") or "").strip()
                    if not LLM_TERM_RE.search(f"{title} {desc}"):
                        continue
                    seen_ids.add(pid)
                    doi = normalize_doi((item.get("links") or {}).get("preprint_doi"))
                    records.append(
                        {
                            "source_api": "OSF Preprints",
                            "query_id": q["query_id"],
                            "year": int(date_str),
                            "lang": "en",
                            "title": title,
                            "authors": "",
                            "venue": provider,
                            "doi": doi,
                            "url": (item.get("links") or {}).get("html") or "",
                            "abstract": desc,
                        }
                    )
    return records


# ---------------------------------------------------------------------------
# 4. Deterministic Deduplication (Exact DOI + Normalized Title)
# ---------------------------------------------------------------------------


def deduplicate(raw_records: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    seen_dois: set[str] = set()
    seen_titles: set[str] = set()
    unique: list[dict[str, Any]] = []
    duplicates = 0

    for rec in raw_records:
        d = normalize_doi(rec.get("doi"))
        t = normalize_title(rec.get("title"))
        if (d and d in seen_dois) or (t and t in seen_titles):
            duplicates += 1
            continue
        if d:
            seen_dois.add(d)
        if t:
            seen_titles.add(t)
        unique.append(rec)

    return unique, duplicates


def main() -> None:
    parser = argparse.ArgumentParser(description="Reproduce multi-API collection and deduplication.")
    parser.add_argument("--output-dir", type=Path, default=Path("./reproduced_output"), help="Output directory.")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print("Running 13 open-API queries across OpenAlex, Crossref, OSF Preprints, and HAL...")
    raw = collect_openalex() + collect_crossref() + collect_osf() + collect_hal()
    unique, n_dup = deduplicate(raw)

    raw_path = args.output_dir / "raw_records.json"
    dedup_path = args.output_dir / "deduplicated_records.csv"

    raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8")
    fieldnames = ["source_api", "query_id", "year", "lang", "authors", "title", "venue", "doi", "url"]
    with dedup_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(unique)

    print(f"Raw records retrieved : {len(raw)}")
    print(f"Duplicates removed    : {n_dup}")
    print(f"Unique records saved  : {len(unique)} -> {dedup_path}")


if __name__ == "__main__":
    main()
