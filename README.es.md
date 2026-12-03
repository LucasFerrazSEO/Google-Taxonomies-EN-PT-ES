[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# Google Taxonomies EN PT ES

[![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg) [![Datos: ver NOTICE](https://img.shields.io/badge/Datos-ver%20NOTICE-lightgrey.svg)](NOTICE.md)

Taxonomías de categorías de productos, de contenido (blog) y del Perfil de
Empresa de Google (antes Google My Business) en **inglés (en-US)**,
**portugués (pt-BR)** y **español (es)**, lado a lado, con el mismo ID en
los tres idiomas. Cada taxonomía viene en CSV, JSON y una lista de texto
por idioma, lista para usar como categorías de blog, categorías de
productos de una tienda en línea, mapeo en Merchant Center o investigación
de categorías del Perfil de Empresa.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con código bajo la licencia MIT y la licencia de los datos de cada fuente indicada en NOTICE.md. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

## De un vistazo

| | |
|---|---|
| Qué es | Conjunto de datos de taxonomías de categorías de Google y afines en inglés, portugués y español, lado a lado con el mismo ID |
| Para quién es | Editores de blogs y sitios de noticias, tiendas en línea, responsables de feeds de Merchant Center, negocios locales que eligen categorías del Perfil de Empresa, desarrolladores |
| Problema que resuelve | Usar las mismas categorías de producto, de contenido o del Perfil de Empresa en tres idiomas, con un ID que las une |
| Qué incluye | Taxonomía de productos de Google, categorías del Perfil de Empresa, IAB Content Taxonomy 3.1, IPTC Media Topics, taxonomía de Shopify, verticales de Google Ads, mapeos y listas para blog |
| Requisitos | Python 3.9+, solo biblioteca estándar (solo para rehacer los archivos con scripts/build.py) |
| Dónde se ejecuta | Archivos estáticos en CSV, JSON y texto, el script de reconstrucción descarga cada fuente |
| Idioma del contenido | Inglés (en-US), portugués (pt-BR) y español (es, más es-419 en el Perfil de Empresa) |
| Superficies relacionadas | Google Merchant Center, Perfil de Empresa de Google, Google Ads, Google Cloud Natural Language, Google Play, Shopify |
| Limitaciones | Las categorías del Perfil de Empresa vienen de listas de terceros, y parte de las traducciones son de este proyecto, no oficiales |
| Licencia | Código MIT, cada conjunto de datos mantiene la licencia de su fuente, traducciones de este proyecto CC BY 4.0 (ver NOTICE.md) |
| Versión | v1.1.0 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`) |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Taxonomías](#taxonomías)
- [Mapeos](#mapeos)
- [Listas listas para blog](#listas-listas-para-blog)
- [Página de búsqueda](#página-de-búsqueda)
- [Formato de los archivos](#formato-de-los-archivos)
- [Cómo usar](#cómo-usar)
- [Volver a generar los archivos](#volver-a-generar-los-archivos)
- [Limitaciones](#limitaciones)
- [Más información](#más-información)
- [Repositorios relacionados](#repositorios-relacionados)
- [Autor](#autor)
- [Licencia](#licencia)

## Taxonomías

| Carpeta | Qué es | Elementos | Niveles | Idiomas | Versión de la fuente |
|---|---|---|---|---|---|
| [`products/google-product-taxonomy`](products/google-product-taxonomy) | Taxonomía de productos de Google (`google_product_category` de Merchant Center) | 5.595 | 7 | en-US, pt-BR, es-ES, todos oficiales | 2021-09-21 |
| [`products/shopify-product-taxonomy`](products/shopify-product-taxonomy) | Taxonomía estándar de productos de Shopify | 14.606 | 8 | en, pt-BR, es, todos oficiales | release v2026-11 |
| [`content/iptc-media-topics`](content/iptc-media-topics) | IPTC Media Topics, la taxonomía de temas del periodismo y del sector editorial | 1.058 temas activos | 6 | en-US, pt-BR, es, oficiales (76 vacíos completados y marcados) | 2026-09-30 |
| [`content/iab-content-taxonomy-3.1`](content/iab-content-taxonomy-3.1) | IAB Tech Lab Content Taxonomy 3.1, usada por blogs, medios y anuncios | 704 | 4 | en oficial, pt-BR y es traducidos por este proyecto | 3.1 |
| [`local/google-business-profile-categories`](local/google-business-profile-categories) | Categorías del Perfil de Empresa de Google, por `gcid` | 4.047 | plana | en, pt-BR, es (España) y es-419 (América Latina) | listas de terceros, noviembre de 2026 |
| [`content/google-cloud-natural-language-categories`](content/google-cloud-natural-language-categories) | Categorías de contenido de Google Cloud Natural Language (v2), las clases que la API devuelve para un texto | 1.288 nodos | 4 | en oficial, pt-BR y es traducidos por este proyecto | v2, noviembre de 2026 |
| [`advertising/google-ads-verticals`](advertising/google-ads-verticals) | Verticales de Google Ads (categorías de productos y servicios) | 2.558 | 6 | en oficial, pt-BR y es traducidos por este proyecto | noviembre de 2026 |
| [`apps/google-play-categories`](apps/google-play-categories) | Categorías de aplicaciones y géneros de juegos de Google Play | 50 | 2 | en, pt-BR, es oficiales | noviembre de 2026 |
| [`classifications/cnae-2.3`](classifications/cnae-2.3) | CNAE 2.3, la clasificación brasileña de actividades económicas (IBGE), de sección a subclase | 2.397 | 5 | pt-BR oficial, en y es traducidos por este proyecto | 2.3 |

## Mapeos

| Carpeta | De → a | Filas | Fuente |
|---|---|---|---|
| [`mappings/gbp-category-to-schema-org`](mappings/gbp-category-to-schema-org) | Categoría del Perfil de Empresa → tipo de schema.org, con la ruta del tipo y un nivel de confianza | 4.047 | este proyecto (schema.org v30.1) |
| [`mappings/shopify-to-google-product-taxonomy`](mappings/shopify-to-google-product-taxonomy) | Categoría de Shopify → categoría de la taxonomía de productos de Google, con la ruta de Google en los tres idiomas | 14.528 | archivo de integración de Shopify, release v2026-11 |
| [`mappings/cnae-to-gbp-category`](mappings/cnae-to-gbp-category) | Subclase de la CNAE → hasta tres categorías sugeridas del Perfil de Empresa (`rank` 1 es la sugerencia de categoría principal) | 1.969 filas para 1.331 subclases | este proyecto, solo sugerencias |

Confianza en los mapeos de este proyecto: `high` es un tipo o categoría hecho para ese negocio exacto, `medium` uno cercano o el tipo padre, `low` uno genérico por falta de opción y `none` (solo en la CNAE) indica que no hay categoría adecuada.

## Listas listas para blog

La carpeta [`blog-starter-sets`](blog-starter-sets) trae listas de categorías de blog para 15 segmentos (clínica, odontología, abogados, contabilidad, tienda en línea, agencia, restaurante, inmobiliaria, escuela, gimnasio, turismo, software, construcción, belleza y mascotas), 197 categorías en total. Cada categoría tiene el nombre en los tres idiomas, el id de la IAB 3.1 y, cuando corresponde, el id de IPTC. Un CSV por segmento y todo junto en `sets.json`.

## Página de búsqueda

`docs/index.html` es una página de búsqueda estática: elige la taxonomía, escribe una palabra en cualquiera de los tres idiomas y copia el id. Con GitHub Pages activado en la carpeta `docs/`, queda en `https://lucasferrazseo.github.io/Google-Taxonomies-EN-PT-ES/`.

Cuál usar:

- **Categorías de blog o sitio de noticias:** IAB 3.1 para un árbol corto y comercial; IPTC Media Topics para un árbol editorial más profundo;
- **Categorías de tienda o catálogo:** la taxonomía de Google si envías feeds a Merchant Center; Shopify si quieres el árbol más detallado y actual;
- **Negocio local:** categorías del Perfil de Empresa, para elegir la categoría principal y las secundarias y comparar los nombres entre idiomas; el mapeo a schema.org da el `@type` del JSON-LD del negocio, y el de la CNAE parte del código de actividad de una empresa brasileña;
- **Anuncios y clasificación de contenido:** verticales de Google Ads y categorías de Cloud Natural Language, las clases que el propio Google usa para audiencias y para textos;
- **Aplicaciones:** categorías de Google Play.

## Formato de los archivos

Cada carpeta tiene los mismos archivos:

- `taxonomy.csv` y `taxonomy.json` con las columnas `id`, `parent_id`, `level`, `name_en`, `name_pt_br`, `name_es`, `path_en`, `path_pt_br`, `path_es` (y columnas adicionales cuando la taxonomía las tiene);
- `en.txt`, `pt-BR.txt`, `es.txt` con una ruta completa por línea (`Nivel 1 > Nivel 2 > Nivel 3`).

Columnas adicionales:

- **IPTC:** `unofficial_translation` indica los idiomas (`pt-BR`, `es`) en los que IPTC todavía no publicó el nombre y este proyecto completó el vacío (fuente en `translations-unofficial.json`);
- **Perfil de Empresa:** `name_es_419` (español de América Latina) y `group_en` (grupo de sector, del conjunto de datos de lobstr.io), además de `es-419.txt`.

Las traducciones de la IAB están en [`content/iab-content-taxonomy-3.1/translations.json`](content/iab-content-taxonomy-3.1/translations.json).

## Cómo usar

Python, buscar una categoría de producto de Google en los tres idiomas:

```python
import csv

with open("products/google-product-taxonomy/taxonomy.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["id"] == "499919":
            print(row["path_en"], "|", row["path_pt_br"], "|", row["path_es"])
```

Línea de comandos, listar el primer nivel de la IAB en español:

```bash
grep -v " > " content/iab-content-taxonomy-3.1/es.txt
```

URL del archivo sin procesar, para cargarlo directo desde GitHub:

```
https://raw.githubusercontent.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES/main/content/iab-content-taxonomy-3.1/taxonomy.csv
```

## Volver a generar los archivos

`scripts/build.py` descarga todas las fuentes y rehace todas las carpetas
solo con la biblioteca estándar de Python.

```bash
python scripts/build.py                    # todo
python scripts/build.py --only google      # una taxonomía
python scripts/build.py --cache raw/       # guarda las descargas para la próxima vez
```

El servidor de IPTC limita las solicitudes automáticas; usa `--cache`
cuando ejecutes el script más de una vez.

## Limitaciones

- La taxonomía de productos de Google no cambia desde 2021-09-21. Merchant Center la sigue aceptando, pero pueden faltar tipos de producto nuevos.
- Google no publica una lista oficial descargable de las categorías del Perfil de Empresa. La lista de aquí viene de listas de terceros (ver [NOTICE](NOTICE.md)) y puede diferir de lo que Google muestra en cada país. Confirma siempre la categoría dentro del Perfil de Empresa antes de elegirla.
- Los nombres en pt-BR y es de la IAB, de las categorías de Cloud Natural Language y de las verticales de Google Ads, los nombres en en y es de la CNAE y 76 nombres de IPTC son traducciones de este proyecto. No son oficiales.
- Los mapeos hechos por este proyecto (Perfil de Empresa a schema.org, CNAE a Perfil de Empresa) son sugerencias editoriales. Revisa la columna `confidence` y el propio negocio antes de usarlos.
- Quedaron fuera, con el motivo: categorías de Google Trends (solo existen en un endpoint no documentado), categorías de video de YouTube (la política de la API limita guardar los datos), un mapeo IAB 2.x a 3.1 (IAB Tech Lab no lo publica) e ISIC Rev.4 / CIIU (los términos de uso de la ONU no permiten redistribuirla).
- La lista de Cloud Natural Language se guarda como copia local (`source-v2.txt`) y la de Google Play como `source.csv`, porque ninguna tiene un archivo estable para descargar. Se actualizan a mano.
- Un workflow mensual (`.github/workflows/rebuild.yml`) rehace los archivos y abre un pull request cuando cambia una fuente; `scripts/diff.py` resume las diferencias.
- El mismo nombre puede aparecer en dos IDs (por ejemplo, dos categorías del Perfil de Empresa con el mismo nombre en español). Cruza siempre por `id`, nunca por nombre.
- Este proyecto no tiene vínculo con Google, Shopify, IPTC ni IAB Tech Lab ni cuenta con su respaldo.

## Más información

Estas páginas explican el tema con más detalle. Están escritas en portugués de Brasil.

- [O que é Google Perfil da Empresa?](https://lucasferrazseo.com/glossario/google-perfil-da-empresa/) (entrada del glosario de Lucas Ferraz SEO): qué es el Perfil de Empresa de Google, quién puede tenerlo y por qué un perfil puede no aparecer en la búsqueda.
- [Como criar e otimizar o perfil da empresa no Google](https://lucasferrazseo.com/blog/seo-local/como-criar-e-otimizar-o-perfil-da-empresa-no-google/) (artículo del blog de Lucas Ferraz SEO): cómo crear, verificar y optimizar un Perfil de Empresa de Google con servicios y atributos.
- [Como planejar a estrutura de site para gerar leads](https://lucasferrazseo.com/blog/sites-para-empresas/estrutura-de-site/) (artículo del blog de Lucas Ferraz SEO): cómo planificar la estructura de un sitio, los tipos de página y los enlaces entre ellas.

## Repositorios relacionados

Otros repositorios de código abierto del mismo autor:

- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): Plantillas de JSON-LD para negocios y publishers brasileños.
- [structured-data-json-ld](https://github.com/LucasFerrazSEO/structured-data-json-ld): Plantillas de JSON-LD organizadas por tipo de sitio y de página, cada una con un @graph completo.
- [keyword-density-report](https://github.com/LucasFerrazSEO/keyword-density-report): CLI de densidad de palabras clave y n-gramas más frecuentes, ajustada al portugués de Brasil.
- [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools): Lista verificada de herramientas de SEO gratuitas y de código abierto por tarea, con licencia y límites.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, creación de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El código (`scripts/`) es MIT, consulta [LICENSE](LICENSE). Cada conjunto
de datos mantiene la licencia de su fuente, y las traducciones hechas por
este proyecto son CC BY 4.0. Detalles y atribuciones en
[NOTICE.md](NOTICE.md).
