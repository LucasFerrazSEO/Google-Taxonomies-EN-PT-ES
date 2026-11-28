# Notice: sources, licenses and attribution

This repository redistributes, converts and translates category taxonomies
published by third parties. Each dataset keeps the license of its source.
This project is not affiliated with or endorsed by any of them.

## Google Product Taxonomy

- **Folder:** `products/google-product-taxonomy/`
- **Source:** Google, `https://www.google.com/basepages/producttype/taxonomy-with-ids.{en-US,pt-BR,es-ES}.txt`, documented at https://support.google.com/merchants/answer/6324436
- **Version:** `Google_Product_Taxonomy_Version: 2021-09-21`
- **License:** Google publishes the files for public download without a stated license. Google remains the owner of the taxonomy. The files here are a format conversion (same IDs and names, CSV and JSON) for convenience. If you are a rights holder and want this folder changed or removed, open an issue.

## Shopify Standard Product Taxonomy

- **Folder:** `products/shopify-product-taxonomy/`
- **Source:** https://github.com/Shopify/product-taxonomy, release `v2026-11`, files `dist/{en,pt-BR,es}/categories.txt`
- **License:** MIT, Copyright (c) Shopify. Full text in [`products/shopify-product-taxonomy/LICENSE-Shopify.txt`](products/shopify-product-taxonomy/LICENSE-Shopify.txt).
- **Changes:** IDs shortened from `gid://shopify/TaxonomyCategory/{id}` to `{id}`; parent and level derived from the ID.

## IPTC Media Topics

- **Folder:** `content/iptc-media-topics/`
- **Source:** IPTC, International Press Telecommunications Council, https://iptc.org/standards/media-topics/, vocabulary `http://cv.iptc.org/newscodes/mediatopic/`, release dated 2026-09-30
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Attribution: "IPTC Media Topics, IPTC, https://iptc.org".
- **Changes:** retired topics removed; 76 labels missing in the pt-BR or es vocabulary filled with translations by this project, flagged in the `unofficial_translation` column and listed in `translations-unofficial.json` (CC BY 4.0).

## IAB Tech Lab Content Taxonomy 3.1

- **Folder:** `content/iab-content-taxonomy-3.1/`
- **Source:** IAB Technology Laboratory, https://github.com/InteractiveAdvertisingBureau/Taxonomies, file `Content Taxonomies/Content Taxonomy 3.1.tsv`
- **License:** Creative Commons Attribution 3.0 (CC BY 3.0), https://creativecommons.org/licenses/by/3.0/, as stated in the source repository. Attribution: "IAB Tech Lab Content Taxonomy 3.1, IAB Technology Laboratory".
- **Changes:** the Portuguese (pt-BR) and Spanish (es) names are translations by this project, not by IAB Tech Lab, in `translations.json` (CC BY 4.0). The English names and IDs are unchanged.

## Google Business Profile categories

- **Folder:** `local/google-business-profile-categories/`
- **Category names and IDs (`gcid`):** defined by Google. Google does not publish a downloadable list; its Business Profile APIs do not allow storing the list.
- **Names per language (en, pt-BR, es, es-419):** compiled from the public lists by Hypetrix, https://hypetrix.com/resources/google-business-profile-categories/ (downloaded November 2026; no license stated by the source).
- **Sector group (`group_en`):** from "Google Business Categories" by lobstr.io, https://github.com/lobstrio/google-business-categories, licensed CC BY 4.0. Attribution: lobstr.io, https://www.lobstr.io/blog/google-business-categories.
- **Note:** this list is not official and can differ from what Google shows in a given country. If you are a rights holder and want this folder changed or removed, open an issue.

## Google Cloud Natural Language content categories

- **Folder:** `content/google-cloud-natural-language-categories/`
- **Source:** Google Cloud documentation, https://cloud.google.com/natural-language/docs/categories (v2 list, copied in `source-v2.txt`, November 2026)
- **License:** the documentation page is licensed under Creative Commons Attribution 4.0 (CC BY 4.0). Attribution: Google Cloud documentation.
- **Changes:** parent nodes derived from the paths; pt-BR and es names translated by this project (`translations-unofficial.json`, CC BY 4.0).

## Google Ads verticals

- **Folder:** `advertising/google-ads-verticals/`
- **Source:** Google Ads API documentation, https://developers.google.com/google-ads/api/data/verticals (file `verticals.csv`)
- **License:** Google Developers documentation content is licensed under CC BY 4.0. Attribution: Google Ads API documentation.
- **Changes:** pt-BR and es names translated by this project (`translations-unofficial.json`, CC BY 4.0).

## Google Play categories

- **Folder:** `apps/google-play-categories/`
- **Source:** Play Console Help, https://support.google.com/googleplay/android-developer/answer/9859673 in English, Portuguese (Brazil) and Spanish (November 2026), copied in `source.csv`
- **License:** the Help Center does not state an open license. Google remains the owner of the category names; the alignment of game genres across languages was made by this project. If you are a rights holder and want this folder changed or removed, open an issue.

## CNAE 2.3

- **Folder:** `classifications/cnae-2.3/`
- **Source:** IBGE, Comissão Nacional de Classificação (CONCLA), https://concla.ibge.gov.br/images/concla/documentacao/CNAE_Subclasses_2_3_Estrutura_Detalhada.xlsx
- **License:** official Brazilian classification published by IBGE for free download; the file does not state a license. Attribution: "IBGE/CONCLA, CNAE 2.3". If you are a rights holder and want this folder changed or removed, open an issue.
- **Changes:** en and es names translated by this project (`translations-unofficial.json`, CC BY 4.0). They are not translations by IBGE.

## Mappings

- **`mappings/shopify-to-google-product-taxonomy/`:** from Shopify's integration file `data/integrations/google/2021-09-21/mappings/from_shopify.yml`, release `v2026-11`, MIT, Copyright (c) Shopify. Rows kept only when both ids exist in the taxonomies of this repository.
- **`mappings/gbp-category-to-schema-org/`:** made by this project (`source.json`, CC BY 4.0). Type names and hierarchy from schema.org v30.1, https://schema.org, licensed CC BY-SA 3.0.
- **`mappings/cnae-to-gbp-category/`:** made by this project (`source.json`, CC BY 4.0), suggestions only.

## Blog starter sets

- **Folder:** `blog-starter-sets/`: made by this project, CC BY 4.0. The ids and paths come from the IAB Tech Lab Content Taxonomy 3.1 and IPTC Media Topics, credited above.

## This project

- **Code** (`scripts/`): MIT, see [LICENSE](LICENSE).
- **Translations, mappings and lists by this project** (IAB, Cloud Natural Language and Google Ads translations, CNAE en and es, 76 IPTC labels, the two mappings above and the blog starter sets): CC BY 4.0, attribution to Lucas Ferraz, https://lucasferraz.com.
