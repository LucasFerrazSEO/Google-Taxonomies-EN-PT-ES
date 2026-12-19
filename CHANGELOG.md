# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Each monthly rebuild that changes data opens a pull request whose body is the
report from `python scripts/diff.py`, which can be pasted here.

## [Unreleased]

<!-- next -->

### Removed

- `local/google-business-profile-categories`: the names came from a third-party list with no stated license, and Google publishes no downloadable list with a license for reuse.
- `mappings/gbp-category-to-schema-org` and `mappings/cnae-to-gbp-category`, which depended on that list.

### Changed

- READMEs with a single author section and one further reading link.

## [1.1.0] - 2026-11-28

### Added

- `content/google-cloud-natural-language-categories`: Google Cloud Natural Language content categories v2, 1,288 nodes (1,091 returned by the API), pt-BR and es translated by this project.
- `advertising/google-ads-verticals`: Google Ads verticals (product and service categories), 2,558 items, pt-BR and es translated by this project.
- `apps/google-play-categories`: Google Play app categories and game genres, 50 items plus 2 top nodes, official names in the three languages.
- `classifications/cnae-2.3`: CNAE 2.3 (IBGE, Brazil), 2,397 codes from section to subclass, official pt-BR, en and es translated by this project.
- `mappings/gbp-category-to-schema-org`: each of the 4,047 Google Business Profile categories mapped to a schema.org type, with confidence (high, medium, low).
- `mappings/shopify-to-google-product-taxonomy`: Shopify release v2026-11 to Google Product Taxonomy, 14,528 rows, from Shopify's own integration file.
- `mappings/cnae-to-gbp-category`: up to three suggested Business Profile categories for each of the 1,331 CNAE subclasses.
- `blog-starter-sets`: ready-made blog category lists for 15 business segments (197 categories) in the three languages, each linked to IAB 3.1 and, where it fits, IPTC.
- `scripts/diff.py`, `.github/workflows/rebuild.yml` (monthly rebuild that opens a pull request when a source changes) and `docs/index.html` (static search page for GitHub Pages).

### Not included

- Google Trends categories: only available from an undocumented endpoint.
- YouTube video categories: the YouTube API policies limit storing API data.
- IAB 2.x to 3.1 mapping: IAB Tech Lab publishes only 1.0 to 2.0 and 2.0 to 2.1.
- ISIC Rev.4 / CIIU structure and the CNAE to ISIC correspondence: the UN terms of use do not allow redistribution.

## [1.0.0] - 2026-11-28

### Added

- Google Product Taxonomy (version 2021-09-21): 5,595 categories with the official English, Brazilian Portuguese and Spanish names, keyed by the Google id.
- Shopify Standard Product Taxonomy (release v2026-11): 14,606 categories in the three languages from the official Shopify distribution.
- IPTC Media Topics (vocabulary of 2026-09-30): 1,058 active topics; 76 missing translations filled and flagged in the `unofficial_translation` column.
- IAB Content Taxonomy 3.1: 704 categories with the official English names; the Brazilian Portuguese and Spanish names are unofficial translations.
- Google Business Profile categories: 4,047 categories keyed by `gcid`, with a Latin American Spanish column (`name_es_419`) and the English group name (`group_en`).
- One `taxonomy.csv`, one `taxonomy.json` and one plain text file per language (`en.txt`, `pt-BR.txt`, `es.txt`) in every taxonomy folder.
- `scripts/build.py` to rebuild every taxonomy from the official sources with the Python standard library only.

[Unreleased]: https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES/releases/tag/v1.0.0
