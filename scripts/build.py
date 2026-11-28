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


# --- helpers for the 1.1.0 additions ------------------------------------------
GCNL_DIR = ROOT / "content" / "google-cloud-natural-language-categories"
ADS_URL = "https://developers.google.com/static/google-ads/api/data/tables/verticals.csv"
PLAY_DIR = ROOT / "apps" / "google-play-categories"
CNAE_URL = "https://concla.ibge.gov.br/images/concla/documentacao/CNAE_Subclasses_2_3_Estrutura_Detalhada.xlsx"
SCHEMA_URL = "https://schema.org/version/latest/schemaorg-current-https-types.csv"
SHOPIFY_GOOGLE_URL = ("https://raw.githubusercontent.com/Shopify/product-taxonomy/{tag}/data/integrations/"
                      "google/2021-09-21/mappings/from_shopify.yml")


def fetch_bytes(url: str, cache: Path | None, name: str) -> bytes:
    if cache is not None and (cache / name).exists():
        return (cache / name).read_bytes()
    req = urllib.request.Request(url, headers={"User-Agent": "taxonomy-builder/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    if cache is not None:
        cache.mkdir(parents=True, exist_ok=True)
        (cache / name).write_bytes(data)
    return data


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write_table(folder: Path, name: str, fields: list[str], rows: list[dict]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})
    with open(folder / f"{name}.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump([{k: r.get(k, "") for k in fields} for r in rows], f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{folder.relative_to(ROOT)}/{name}: {len(rows)} rows")


def read_xlsx_rows(data: bytes) -> list[list[str]]:
    """Minimal reader for the first sheet of an .xlsx file (standard library only)."""
    import zipfile
    import xml.etree.ElementTree as ET
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    z = zipfile.ZipFile(io.BytesIO(data))
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
            shared.append("".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t")))
    sheet = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))[0]
    rows = []
    for row in ET.fromstring(z.read(sheet)).iter(f"{{{ns['m']}}}row"):
        cells: dict[int, str] = {}
        for c in row.findall("m:c", ns):
            ref = re.match(r"([A-Z]+)", c.get("r", "A")).group(1)
            col = 0
            for ch in ref:
                col = col * 26 + ord(ch) - 64
            v = c.find("m:v", ns)
            if c.get("t") == "s" and v is not None:
                val = shared[int(v.text)]
            elif c.get("t") == "inlineStr":
                val = "".join(t.text or "" for t in c.iter(f"{{{ns['m']}}}t"))
            else:
                val = v.text if v is not None else ""
            cells[col - 1] = (val or "").strip()
        if cells:
            rows.append([cells.get(i, "") for i in range(max(cells) + 1)])
    return rows


# --- Google Cloud Natural Language content categories (v2) -------------------
def build_gcnl(cache: Path | None) -> None:
    folder = GCNL_DIR
    official = [l.strip() for l in (folder / "source-v2.txt").read_text(encoding="utf-8").splitlines() if l.strip().startswith("/")]
    official_set = set(official)
    tr = load_json(folder / "translations-unofficial.json")
    nodes: dict[str, dict] = {}
    for path in official:
        parts = path.strip("/").split("/")
        for i in range(1, len(parts) + 1):
            pid = "/" + "/".join(parts[:i])
            if pid not in nodes:
                t = tr.get(pid, {})
                nodes[pid] = {"id": pid, "parent_id": "/" + "/".join(parts[:i - 1]) if i > 1 else "",
                              "name_en": parts[i - 1], "name_pt_br": t.get("pt-BR", ""), "name_es": t.get("es", "")}
    rows = sorted(nodes.values(), key=lambda r: r["id"])
    for r in rows:
        r["returned_by_api"] = "yes" if r["id"] in official_set else "no"
    fill_paths(rows)
    write_outputs(folder, rows, extra=["returned_by_api"])


# --- Google Ads verticals ----------------------------------------------------
def build_ads(cache: Path | None) -> None:
    folder = ROOT / "advertising" / "google-ads-verticals"
    text = fetch(ADS_URL, cache, "google-ads-verticals.csv").lstrip("﻿")
    tr = load_json(folder / "translations-unofficial.json")
    rows = []
    for rec in csv.DictReader(io.StringIO(text)):
        vid = rec["Criterion ID"].strip()
        parent = rec["Parent ID"].strip()
        t = tr.get(vid, {})
        rows.append({"id": vid, "parent_id": "" if parent in ("", "0") else parent,
                     "name_en": rec["Category"].strip().strip("/").split("/")[-1],
                     "name_pt_br": t.get("pt-BR", ""), "name_es": t.get("es", "")})
    fill_paths(rows)
    write_outputs(folder, rows)


# --- Google Play app and game categories -------------------------------------
def build_play(cache: Path | None) -> None:
    folder = PLAY_DIR
    tops = {"app": ("Apps", "Apps", "Aplicaciones"), "game": ("Games", "Jogos", "Juegos")}
    rows = [{"id": k, "parent_id": "", "name_en": v[0], "name_pt_br": v[1], "name_es": v[2]} for k, v in tops.items()]
    with open(folder / "source.csv", encoding="utf-8-sig") as f:
        for rec in csv.DictReader(f):
            slug = re.sub(r"[^a-z0-9]+", "-", rec["en"].lower()).strip("-")
            kind = {"app": "app", "jogo": "game", "game": "game"}[rec["tipo"].strip()]
            rows.append({"id": f"{kind}/{slug}", "parent_id": kind,
                         "name_en": rec["en"], "name_pt_br": rec["pt-BR"], "name_es": rec["es"]})
    fill_paths(rows)
    write_outputs(folder, rows)


# --- CNAE 2.3 (IBGE) ----------------------------------------------------------
def build_cnae(cache: Path | None) -> None:
    folder = ROOT / "classifications" / "cnae-2.3"
    data = read_xlsx_rows(fetch_bytes(CNAE_URL, cache, "cnae-2.3.xlsx"))
    tr = load_json(folder / "translations-unofficial.json")
    rows, last = [], {}
    for rec in data:
        rec = rec + [""] * (6 - len(rec))
        name = rec[5]
        level = next((i for i in range(5) if rec[i]), None)
        if level is None or not name or rec[level] in ("Seção", "Códigos"):
            continue
        code = rec[level]
        last[level] = code
        for k in list(last):
            if k > level:
                del last[k]
        parent = last.get(level - 1, "") if level > 0 else ""
        t = tr.get(code, {})
        rows.append({"id": code, "parent_id": parent, "name_pt_br": name,
                     "name_en": t.get("en", ""), "name_es": t.get("es", "")})
    fill_paths(rows)
    write_outputs(folder, rows)


# --- Mappings -----------------------------------------------------------------
def _tax(folder: str) -> dict[str, dict]:
    with open(ROOT / folder / "taxonomy.csv", encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def build_map_shopify_google(cache: Path | None) -> None:
    text = fetch(SHOPIFY_GOOGLE_URL.format(tag=SHOPIFY_TAG), cache, "shopify-from_shopify.yml")
    shop = _tax("products/shopify-product-taxonomy")
    goog = _tax("products/google-product-taxonomy")
    rows, current, in_output = [], None, False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("- input:"):
            current, in_output = None, False
        elif s.startswith("product_category_id:") and not in_output:
            current = s.split(":", 1)[1].strip().strip("'\"") or None
        elif s.startswith("output:"):
            in_output = True
        elif in_output and s.startswith("- ") and current:
            gid = s[2:].strip().strip("'\"")
            if current in shop and gid in goog:
                rows.append({"shopify_id": current, "shopify_path_en": shop[current]["path_en"],
                             "google_id": gid, "google_path_en": goog[gid]["path_en"],
                             "google_path_pt_br": goog[gid]["path_pt_br"], "google_path_es": goog[gid]["path_es"]})
    write_table(ROOT / "mappings" / "shopify-to-google-product-taxonomy", "mapping",
                ["shopify_id", "shopify_path_en", "google_id", "google_path_en", "google_path_pt_br", "google_path_es"], rows)


def build_map_gcid_schema(cache: Path | None) -> None:
    folder = ROOT / "mappings" / "gbp-category-to-schema-org"
    mapping = load_json(folder / "source.json")
    if not mapping:
        print(f"{folder.relative_to(ROOT)}: skipped (no source.json)")
        return
    parents: dict[str, list[str]] = {}
    for rec in csv.DictReader(io.StringIO(fetch(SCHEMA_URL, cache, "schemaorg-types.csv"))):
        parents[rec["label"]] = [p.strip().rsplit("/", 1)[-1] for p in rec.get("subTypeOf", "").split(",") if p.strip()]

    def chain(t: str) -> str:
        out, seen = [t], {t}
        while parents.get(out[-1]):
            nxt = parents[out[-1]][0]
            if nxt in seen:
                break
            out.append(nxt)
            seen.add(nxt)
        return " > ".join(reversed(out))

    gbp = _tax("local/google-business-profile-categories")
    rows = []
    for gcid, m in sorted(mapping.items()):
        g = gbp.get(gcid, {})
        rows.append({"gcid": gcid, "name_en": g.get("name_en", ""), "name_pt_br": g.get("name_pt_br", ""),
                     "name_es": g.get("name_es", ""), "schema_type": m["type"],
                     "schema_url": f"https://schema.org/{m['type']}", "schema_path": chain(m["type"]),
                     "confidence": m["confidence"]})
    write_table(folder, "mapping", ["gcid", "name_en", "name_pt_br", "name_es", "schema_type", "schema_url",
                                    "schema_path", "confidence"], rows)


def build_map_cnae_gcid(cache: Path | None) -> None:
    folder = ROOT / "mappings" / "cnae-to-gbp-category"
    mapping = load_json(folder / "source.json")
    if not mapping:
        print(f"{folder.relative_to(ROOT)}: skipped (no source.json)")
        return
    cnae = _tax("classifications/cnae-2.3")
    gbp = _tax("local/google-business-profile-categories")
    rows = []
    for code, m in sorted(mapping.items()):
        c = cnae.get(code, {})
        for rank, gcid in enumerate(m.get("gcids", []), 1):
            g = gbp.get(gcid, {})
            rows.append({"cnae_code": code, "cnae_name_pt_br": c.get("name_pt_br", ""), "cnae_name_en": c.get("name_en", ""),
                         "rank": rank, "gcid": gcid, "gcid_name_pt_br": g.get("name_pt_br", ""),
                         "gcid_name_en": g.get("name_en", ""), "gcid_name_es": g.get("name_es", ""),
                         "confidence": m.get("confidence", "")})
    write_table(folder, "mapping", ["cnae_code", "cnae_name_pt_br", "cnae_name_en", "rank", "gcid", "gcid_name_pt_br",
                                    "gcid_name_en", "gcid_name_es", "confidence"], rows)


BUILDERS = {
    "google": build_google,
    "shopify": build_shopify,
    "iptc": build_iptc,
    "iab": build_iab,
    "gbp": build_gbp,
    "gcnl": build_gcnl,
    "ads": build_ads,
    "play": build_play,
    "cnae": build_cnae,
    "map-shopify-google": build_map_shopify_google,
    "map-gcid-schema": build_map_gcid_schema,
    "map-cnae-gcid": build_map_cnae_gcid,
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
