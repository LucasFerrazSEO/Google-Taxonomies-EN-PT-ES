**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# Google Taxonomies EN PT ES

[![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg) [![Data: see NOTICE](https://img.shields.io/badge/Data-see%20NOTICE-lightgrey.svg)](NOTICE.md)

Product, content (blog) and Google Business Profile category taxonomies in
**English (en-US)**, **Portuguese (pt-BR)** and **Spanish (es)**, side by
side, with the same ID in every language. Each taxonomy ships as CSV, JSON
and one plain text list per language, ready to use as blog categories,
product categories in a store, Merchant Center mapping or Business Profile
category research.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with code under the MIT license and the data license of each source listed in NOTICE.md. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| What it is | Dataset of Google and related category taxonomies in English, Portuguese and Spanish, side by side with the same ID |
| Who it is for | Blog and news site editors, online stores, Merchant Center feed managers, local businesses choosing Business Profile categories, developers |
| Problem it solves | Using the same product, content or Business Profile categories in three languages, with one ID that joins them |
| What it includes | Google Product Taxonomy, Google Business Profile categories, IAB Content Taxonomy 3.1, IPTC Media Topics, Shopify taxonomy, Google Ads verticals, mappings and blog starter sets |
| Requirements | Python 3.9+, standard library only (only to rebuild the files with scripts/build.py) |
| Runs on | Static CSV, JSON and text files, the rebuild script downloads every source |
| Content language | English (en-US), Portuguese (pt-BR) and Spanish (es, plus es-419 for Business Profile) |
| Related surfaces | Google Merchant Center, Google Business Profile, Google Ads, Google Cloud Natural Language, Google Play, Shopify |
| Limitations | Business Profile categories come from third-party lists, and part of the translations are made by this project, not official |
| License | Code MIT, each dataset keeps its source license, translations by this project CC BY 4.0 (see NOTICE.md) |
| Version | v1.1.0 |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`) |

## Contents

- [At a glance](#at-a-glance)
- [Taxonomies](#taxonomies)
- [Mappings](#mappings)
- [Blog starter sets](#blog-starter-sets)
- [Search page](#search-page)
- [File format](#file-format)
- [Usage](#usage)
- [Rebuilding the files](#rebuilding-the-files)
- [Limitations](#limitations)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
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
| [`content/google-cloud-natural-language-categories`](content/google-cloud-natural-language-categories) | Google Cloud Natural Language content categories (v2), the classes the API returns for a text | 1,288 nodes | 4 | en official, pt-BR and es translated by this project | v2, November 2026 |
| [`advertising/google-ads-verticals`](advertising/google-ads-verticals) | Google Ads verticals (product and service categories) | 2,558 | 6 | en official, pt-BR and es translated by this project | November 2026 |
| [`apps/google-play-categories`](apps/google-play-categories) | Google Play app categories and game genres | 50 | 2 | en, pt-BR, es official | November 2026 |
| [`classifications/cnae-2.3`](classifications/cnae-2.3) | CNAE 2.3, the Brazilian classification of economic activities (IBGE), from section to subclass | 2,397 | 5 | pt-BR official, en and es translated by this project | 2.3 |

## Mappings

| Folder | From → to | Rows | Source |
|---|---|---|---|
| [`mappings/gbp-category-to-schema-org`](mappings/gbp-category-to-schema-org) | Google Business Profile category → schema.org type, with the type path and a confidence level | 4,047 | this project (schema.org v30.1) |
| [`mappings/shopify-to-google-product-taxonomy`](mappings/shopify-to-google-product-taxonomy) | Shopify category → Google Product Taxonomy category, with the Google path in the three languages | 14,528 | Shopify integration file, release v2026-11 |
| [`mappings/cnae-to-gbp-category`](mappings/cnae-to-gbp-category) | CNAE subclass → up to three suggested Business Profile categories (rank 1 is the suggested primary) | 1,969 rows for 1,331 subclasses | this project, suggestions only |

Confidence in the mappings made by this project: `high` means a type or category made for that exact business, `medium` a close or parent one, `low` a generic fallback, `none` (CNAE only) no suitable category.

## Blog starter sets

[`blog-starter-sets`](blog-starter-sets) has ready-made blog category lists for 15 business segments (clinics, dental, law, accounting, online stores, agencies, restaurants, real estate, schools, gyms, travel, software, construction, beauty and pet care), 197 categories in all. Each category has its name in the three languages, the IAB 3.1 id and, where it fits, the IPTC id. One CSV per segment and everything together in `sets.json`.

## Search page

`docs/index.html` is a static search page: pick a taxonomy, type a word in any of the three languages and copy the id. Once GitHub Pages is enabled for the `docs/` folder it runs at `https://lucasferrazseo.github.io/Google-Taxonomies-EN-PT-ES/`.

Which one to pick:

- **Blog or news site categories:** IAB 3.1 for a short, commercial-friendly tree; IPTC Media Topics for a deeper editorial tree.
- **Store or catalog categories:** Google Product Taxonomy if you send feeds to Merchant Center; Shopify if you want the most detailed and current tree.
- **Local business:** Google Business Profile categories, to choose primary and secondary categories and to compare names across languages; the schema.org mapping gives the `@type` for the business JSON-LD, and the CNAE mapping starts from the activity code of a Brazilian company.
- **Ads and content classification:** Google Ads verticals and the Cloud Natural Language categories, the classes Google itself uses for audiences and for text.
- **Apps:** Google Play categories.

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
- The pt-BR and es names of the IAB taxonomy, the Cloud Natural Language categories and the Google Ads verticals, the en and es names of the CNAE, and 76 IPTC labels are translations made by this project. They are not official.
- The mappings made by this project (Business Profile to schema.org, CNAE to Business Profile) are editorial suggestions. Check the `confidence` column and the business itself before using them.
- Not included, with the reason: Google Trends categories (undocumented endpoint only), YouTube video categories (the API policies limit storing the data), an IAB 2.x to 3.1 mapping (not published by IAB Tech Lab) and ISIC Rev.4 / CIIU (the UN terms of use do not allow redistribution).
- The Cloud Natural Language list is kept as a local copy (`source-v2.txt`) and the Google Play list as `source.csv`, because neither has a stable file to download. They are updated by hand.
- A monthly workflow (`.github/workflows/rebuild.yml`) rebuilds the files and opens a pull request when a source changes; differences are summarized by `scripts/diff.py`.
- The same name can appear under two IDs (for example, two Business Profile categories with the same Spanish name). Always join by `id`, never by name.
- This project is not affiliated with or endorsed by Google, Shopify, IPTC or IAB Tech Lab.

## Learn more

These pages explain the subject in more depth. They are written in Brazilian Portuguese.

- [O que é Google Perfil da Empresa?](https://lucasferrazseo.com/glossario/google-perfil-da-empresa/) (glossary entry, Lucas Ferraz SEO): what Google Business Profile is, who can have one and why a profile may not show in search.
- [Como criar e otimizar o perfil da empresa no Google](https://lucasferrazseo.com/blog/seo-local/como-criar-e-otimizar-o-perfil-da-empresa-no-google/) (article on the Lucas Ferraz SEO blog): how to create, verify and optimize a Google Business Profile with services and attributes.
- [Como planejar a estrutura de site para gerar leads](https://lucasferrazseo.com/blog/sites-para-empresas/estrutura-de-site/) (article on the Lucas Ferraz SEO blog): how to plan a site's structure, page types and the links between them.

## Related repositories

Other open source repositories by the same author:

- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian businesses and publishers.
- [structured-data-json-ld](https://github.com/LucasFerrazSEO/structured-data-json-ld): JSON-LD templates organized by type of website and page, each a complete @graph.
- [keyword-density-report](https://github.com/LucasFerrazSEO/keyword-density-report): CLI for keyword density and top n-grams, tuned for Brazilian Portuguese.
- [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools): Verified list of free and open source SEO tools by task, with license and limits.

## Author

[Lucas Ferraz](https://lucasferraz.com) is a specialist in SEO, website development and Generative Engine Optimization and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The code (`scripts/`) is MIT, see [LICENSE](LICENSE). Each dataset keeps
the license of its source, and the translations made by this project are
CC BY 4.0. Details and attributions in [NOTICE.md](NOTICE.md).
