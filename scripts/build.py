#!/usr/bin/env python3
"""Build the multilingual taxonomy files (en, pt-BR, es) from the official sources.

Standard library only. Usage:

    python scripts/build.py                 # download every source and rebuild
    python scripts/build.py --cache DIR     # reuse raw files already in DIR

Every taxonomy folder gets the same set of files:

    taxonomy.csv   id, parent_id, level, name_en, name_pt_br, name_es, path_en, path_pt_br, path_es
    taxonomy.json  the same rows as a list of objects
    en.txt, pt-BR.txt, es.txt   one full path per line (Level 1 > Level 2 > ...)
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("en", "pt-BR", "es")
COL = {"en": "en", "pt-BR": "pt_br", "es": "es"}
SEP = " > "

GOOGLE_URL = "https://www.google.com/basepages/producttype/taxonomy-with-ids.{lang}.txt"
GOOGLE_LANG = {"en": "en-US", "pt-BR": "pt-BR", "es": "es-ES"}

SHOPIFY_TAG = "v2026-11"
SHOPIFY_URL = "https://raw.githubusercontent.com/Shopify/product-taxonomy/{tag}/dist/{lang}/categories.txt"

IPTC_URL = "https://cv.iptc.org/newscodes/mediatopic/?format=json&lang={lang}"
IPTC_LANG = {"en": "en-US", "pt-BR": "pt-BR", "es": "es"}

IAB_URL = ("https://raw.githubusercontent.com/InteractiveAdvertisingBureau/Taxonomies/main/"
           "Content%20Taxonomies/Content%20Taxonomy%203.1.tsv")

GBP_HYPETRIX_URL = "https://hypetrix.com/wp-json/hypetrix/v1/gbp-categories/csv?lang={lang}"
GBP_LOBSTR_URL = "https://raw.githubusercontent.com/lobstrio/google-business-categories/main/data/google-business-categories.csv"


def fetch(url: str, cache: Path | None, name: str) -> str:
    if cache is not None:
        local = cache / name
        if local.exists():
            return local.read_text(encoding="utf-8")
    req = urllib.request.Request(url, headers={"User-Agent": "taxonomy-builder/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        text = resp.read().decode("utf-8")
    if cache is not None:
        cache.mkdir(parents=True, exist_ok=True)
        (cache / name).write_text(text, encoding="utf-8")
    return text


def write_outputs(folder: Path, rows: list[dict], extra: list[str] | None = None) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    fields = (["id", "parent_id", "level"] + [f"name_{COL[l]}" for l in LANGS]
              + [f"path_{COL[l]}" for l in LANGS] + (extra or []))
    with open(folder / "taxonomy.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})
    with open(folder / "taxonomy.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump([{k: r.get(k, "") for k in fields} for r in rows], f, ensure_ascii=False, indent=1)
        f.write("\n")
    for lang in LANGS:
        paths = [r[f"path_{COL[lang]}"] for r in rows if r[f"path_{COL[lang]}"]]
        (folder / f"{lang}.txt").write_text("\n".join(paths) + "\n", encoding="utf-8", newline="\n")
    print(f"{folder.relative_to(ROOT)}: {len(rows)} rows")


def fill_paths(rows: list[dict]) -> None:
    """Compute path_* from name_* and parent_id (rows must allow parent lookup)."""
    by_id = {r["id"]: r for r in rows}
    for r in rows:
        for lang in LANGS:
            key = f"name_{COL[lang]}"
            parts, node, ok = [], r, True
            while node is not None:
                if not node[key]:
                    ok = False
                    break
                parts.append(node[key])
                node = by_id.get(node["parent_id"]) if node["parent_id"] else None
            r[f"path_{COL[lang]}"] = SEP.join(reversed(parts)) if ok else ""
        depth, node = 1, r
        while node["parent_id"]:
            node = by_id[node["parent_id"]]
            depth += 1
        r["level"] = depth


# --- Google Product Taxonomy -------------------------------------------------
def build_google(cache: Path | None) -> None:
    per_lang: dict[str, dict[str, str]] = {}
    version = ""
    for lang in LANGS:
        src = GOOGLE_LANG[lang]
        text = fetch(GOOGLE_URL.format(lang=src), cache, f"google-{src}.txt")
        ids: dict[str, str] = {}
        for line in text.splitlines():
            if line.startswith("#"):
                version = line.split(":", 1)[1].strip()
                continue
            if not line.strip():
                continue
            gid, path = line.split(" - ", 1)
            ids[gid.strip()] = path.strip()
        per_lang[lang] = ids
    en = per_lang["en"]
    path_to_id = {p: i for i, p in en.items()}
    rows = []
    for gid, path in en.items():
        parts = path.split(SEP)
        parent = path_to_id.get(SEP.join(parts[:-1]), "") if len(parts) > 1 else ""
        row = {"id": gid, "parent_id": parent, "level": len(parts)}
        for lang in LANGS:
            p = per_lang[lang].get(gid, "")
            row[f"path_{COL[lang]}"] = p
            row[f"name_{COL[lang]}"] = p.split(SEP)[-1] if p else ""
        rows.append(row)
    write_outputs(ROOT / "products" / "google-product-taxonomy", rows)
    print(f"  Google_Product_Taxonomy_Version: {version}")


# --- Shopify Product Taxonomy ------------------------------------------------
def build_shopify(cache: Path | None) -> None:
    per_lang: dict[str, dict[str, str]] = {}
    for lang in LANGS:
        text = fetch(SHOPIFY_URL.format(tag=SHOPIFY_TAG, lang=lang), cache, f"shopify-{lang}.txt")
        ids = {}
        for line in text.splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            gid, path = line.split(" : ", 1)
            ids[gid.strip().rsplit("/", 1)[-1]] = path.strip()
        per_lang[lang] = ids
    rows = []
    for sid, path in per_lang["en"].items():
        parent = sid.rsplit("-", 1)[0] if "-" in sid else ""
        row = {"id": sid, "parent_id": parent, "level": sid.count("-") + 1}
        for lang in LANGS:
            p = per_lang[lang].get(sid, "")
            row[f"path_{COL[lang]}"] = p
            row[f"name_{COL[lang]}"] = p.split(SEP)[-1] if p else ""
        rows.append(row)
    write_outputs(ROOT / "products" / "shopify-product-taxonomy", rows)
    print(f"  Shopify release: {SHOPIFY_TAG}")


# --- IPTC Media Topics -------------------------------------------------------
def build_iptc(cache: Path | None) -> None:
    concepts: dict[str, dict] = {}
    released = ""
    for lang in LANGS:
        src = IPTC_LANG[lang]
        data = json.loads(fetch(IPTC_URL.format(lang=src), cache, f"iptc-{src}.json"))
        released = data.get("dateReleased", released)
        for c in data["conceptSet"]:
            if "retired" in c:
                continue
            code = c["qcode"].split(":", 1)[1]
            entry = concepts.setdefault(code, {"id": code, "parent_id": ""})
            broader = [b for b in c.get("broader", []) if "mediatopic" in b]
            if broader:
                entry["parent_id"] = broader[0].rsplit("/", 1)[-1].split(":")[-1]
            entry[f"name_{COL[lang]}"] = (c.get("prefLabel") or {}).get(src, "").strip()
    folder = ROOT / "content" / "iptc-media-topics"
    concepts = {k: v for k, v in concepts.items() if v.get("name_en")}
    # IPTC has not published every label in every language yet: fill the gaps with our
    # own translation and flag them in the unofficial_translation column.
    fallback = json.loads((folder / "translations-unofficial.json").read_text(encoding="utf-8"))
    for code, entry in concepts.items():
        filled = []
        for lang, name in fallback.get(code, {}).items():
            if not entry.get(f"name_{COL[lang]}"):
                entry[f"name_{COL[lang]}"] = name
                filled.append(lang)
        entry["unofficial_translation"] = " ".join(filled)
    rows = sorted(concepts.values(), key=lambda r: r["id"])
    for r in rows:
        if r["parent_id"] and r["parent_id"] not in concepts:
            r["parent_id"] = ""
    fill_paths(rows)
    write_outputs(folder, rows, extra=["unofficial_translation"])
    missing = {l: sum(1 for r in rows if not r[f"name_{COL[l]}"]) for l in LANGS}
    flagged = sum(1 for r in rows if r["unofficial_translation"])
    print(f"  IPTC release: {released}; still missing: {missing}; unofficial fills: {flagged}")


# --- IAB Content Taxonomy 3.1 ------------------------------------------------
def build_iab(cache: Path | None) -> None:
    folder = ROOT / "content" / "iab-content-taxonomy-3.1"
    text = fetch(IAB_URL, cache, "iab31.tsv")
    reader = list(csv.reader(io.StringIO(text), delimiter="\t"))[2:]
    translations = json.loads((folder / "translations.json").read_text(encoding="utf-8"))
    rows = []
    for x in reader:
        if not x or not x[0].strip():
            continue
        iid = x[0].strip()
        t = translations.get(iid, {})
        rows.append({
            "id": iid,
            "parent_id": x[1].strip(),
            "name_en": x[2].strip(),
            "name_pt_br": t.get("pt-BR", ""),
            "name_es": t.get("es", ""),
        })
    fill_paths(rows)
    write_outputs(folder, rows)


# --- Google Business Profile categories (third-party lists) ------------------
def build_gbp(cache: Path | None) -> None:
    """Flat list keyed by gcid. Names per language from the Hypetrix CSVs, sector group
    (English) from the lobstr.io dataset (CC BY 4.0). Spanish: es = Spain, es_419 = Latin America."""
    folder = ROOT / "local" / "google-business-profile-categories"
    names: dict[str, dict[str, str]] = {}
    for key, param in (("en", "en"), ("pt-BR", "pt"), ("es", "es"), ("es-419", "es-419")):
        text = fetch(GBP_HYPETRIX_URL.format(lang=param), cache, f"gbp-hypetrix-{param}.csv").lstrip("﻿")
        for rec in csv.DictReader(io.StringIO(text)):
            gcid = rec["Category ID"].strip()
            names.setdefault(gcid, {})[key] = rec["Category"].strip()
    groups = {}
    text = fetch(GBP_LOBSTR_URL, cache, "gbp-lobstr.csv").lstrip("﻿")
    for rec in csv.DictReader(io.StringIO(text)):
        groups[rec["gcid"].strip()] = rec["group"].strip()
    rows = []
    for gcid in sorted(names):
        n = names[gcid]
        row = {"id": gcid, "parent_id": "", "level": 1, "group_en": groups.get(gcid, ""), "name_es_419": n.get("es-419", "")}
        for lang in LANGS:
            row[f"name_{COL[lang]}"] = n.get(lang, "")
            row[f"path_{COL[lang]}"] = n.get(lang, "")
        rows.append(row)
    write_outputs(folder, rows, extra=["name_es_419", "group_en"])
    (folder / "es-419.txt").write_text(
        "\n".join(r["name_es_419"] for r in rows if r["name_es_419"]) + "\n", encoding="utf-8", newline="\n")
    print(f"  with sector group: {sum(1 for r in rows if r['group_en'])} of {len(rows)}")


BUILDERS = {
    "google": build_google,
    "shopify": build_shopify,
    "iptc": build_iptc,
    "iab": build_iab,
    "gbp": build_gbp,
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cache", type=Path, help="folder with raw source files (read first, written after download)")
    ap.add_argument("--only", choices=sorted(BUILDERS), action="append", help="build only these taxonomies")
    args = ap.parse_args()
    for name in args.only or BUILDERS:
        BUILDERS[name](args.cache)
    return 0


if __name__ == "__main__":
    sys.exit(main())
