**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# Google Taxonomies EN PT ES

[![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg) [![Data: see NOTICE](https://img.shields.io/badge/Data-see%20NOTICE-lightgrey.svg)](NOTICE.md)

Product, content (blog) and Google Business Profile category taxonomies in
**English (en-US)**, **Portuguese (pt-BR)** and **Spanish (es)**, side by
side, with the same ID in every language. Each taxonomy ships as CSV, JSON
and one plain text list per language, ready to use as blog categories,
product categories in a store, Merchant Center mapping or Business Profile
category research.

## Contents

- [Taxonomies](#taxonomies)
- [File format](#file-format)
- [Usage](#usage)
- [Rebuilding the files](#rebuilding-the-files)
- [Limitations](#limitations)
- [Author](#author)
- [License](#license)

## Taxonomies

| Folder | What it is | Items | Levels | Languages | Source version |
|---|---|---|---|---|---|
| [`products/google-product-taxonomy`](products/google-product-taxonomy) | Google Product Taxonomy (Merchant Center `google_product_category`) | 5,595 | 7 | en-US, pt-BR, es-ES, all official | 2021-09-21 |
| [`products/shopify-product-taxonomy`](products/shopify-product-taxonomy) | Shopify Standard Product Taxonomy | 14,606 | 8 | en, pt-BR, es, all official | release v2026-11 |
| [`content/iptc-media-topics`](content/iptc-media-topics) | IPTC Media Topics, the news and editorial subject taxonomy | 1,058 active topics | 6 | en-US, pt-BR, es, official (76 gaps filled, flagged) | 2026-09-30 |
| [`content/iab-content-taxonomy-3.1`](content/iab-content-taxonomy-3.1) | IAB Tech Lab Content Taxonomy 3.1, used for blogs, publishers and ads | 704 | 4 | en official, pt-BR and es translated by this project | 3.1 |
| [`local/google-business-profile-categories`](local/google-business-profile-categories) | Google Business Profile categories, keyed by `gcid` | 4,047 | flat | en, pt-BR, es (Spain) and es-419 (Latin America) | third-party lists, November 2026 |

Which one to pick:

- **Blog or news site categories:** IAB 3.1 for a short, commercial-friendly tree; IPTC Media Topics for a deeper editorial tree.
- **Store or catalog categories:** Google Product Taxonomy if you send feeds to Merchant Center; Shopify if you want the most detailed and current tree.
- **Local business:** Google Business Profile categories, to choose primary and secondary categories and to compare names across languages.

## File format

Every folder has the same files:

- `taxonomy.csv` and `taxonomy.json` with the columns `id`, `parent_id`, `level`, `name_en`, `name_pt_br`, `name_es`, `path_en`, `path_pt_br`, `path_es` (plus extra columns where a taxonomy has them);
- `en.txt`, `pt-BR.txt`, `es.txt` with one full path per line (`Level 1 > Level 2 > Level 3`).

Extra columns:

- **IPTC:** `unofficial_translation` lists the languages (`pt-BR`, `es`) where IPTC has not published a label yet and this project filled the gap (source in `translations-unofficial.json`);
- **Google Business Profile:** `name_es_419` (Latin American Spanish) and `group_en` (sector group, from the lobstr.io dataset), plus `es-419.txt`.

The IAB translations live in [`content/iab-content-taxonomy-3.1/translations.json`](content/iab-content-taxonomy-3.1/translations.json).

## Usage

Python, find a Google product category in the three languages:

```python
import csv

with open("products/google-product-taxonomy/taxonomy.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["id"] == "499919":
            print(row["path_en"], "|", row["path_pt_br"], "|", row["path_es"])
```

Command line, list the top level of the IAB taxonomy in Portuguese:

```bash
grep -v " > " content/iab-content-taxonomy-3.1/pt-BR.txt
```

Raw file URL, to load straight from GitHub:

```
https://raw.githubusercontent.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES/main/content/iab-content-taxonomy-3.1/taxonomy.csv
```

## Rebuilding the files

`scripts/build.py` downloads every source and rebuilds all folders with
the Python standard library only.

```bash
python scripts/build.py                    # everything
python scripts/build.py --only google      # one taxonomy
python scripts/build.py --cache raw/       # keep the raw downloads for the next run
```

The IPTC server limits automated requests; use `--cache` when you run the
script more than once.

## Limitations

- The Google Product Taxonomy has not changed since 2021-09-21. Google still accepts it in Merchant Center, but new product types may be missing.
- Google does not publish an official downloadable list of Business Profile categories. The list here comes from third-party lists (see [NOTICE](NOTICE.md)) and can drift from what Google shows in a given country. Always confirm the category inside Business Profile before choosing it.
- The pt-BR and es names of the IAB taxonomy, and 76 IPTC labels, are translations made by this project. They are not official.
- The same name can appear under two IDs (for example, two Business Profile categories with the same Spanish name). Always join by `id`, never by name.
- This project is not affiliated with or endorsed by Google, Shopify, IPTC or IAB Tech Lab.

## Author

[Lucas Ferraz](https://lucasferraz.com) is a specialist in SEO, website development and Generative Engine Optimization and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com).

## License

The code (`scripts/`) is MIT, see [LICENSE](LICENSE). Each dataset keeps
the license of its source, and the translations made by this project are
CC BY 4.0. Details and attributions in [NOTICE.md](NOTICE.md).
