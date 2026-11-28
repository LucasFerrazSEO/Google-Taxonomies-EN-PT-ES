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

## Contenido

- [Taxonomías](#taxonomías)
- [Formato de los archivos](#formato-de-los-archivos)
- [Cómo usar](#cómo-usar)
- [Volver a generar los archivos](#volver-a-generar-los-archivos)
- [Limitaciones](#limitaciones)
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

Cuál usar:

- **Categorías de blog o sitio de noticias:** IAB 3.1 para un árbol corto y comercial; IPTC Media Topics para un árbol editorial más profundo;
- **Categorías de tienda o catálogo:** la taxonomía de Google si envías feeds a Merchant Center; Shopify si quieres el árbol más detallado y actual;
- **Negocio local:** categorías del Perfil de Empresa, para elegir la categoría principal y las secundarias y comparar los nombres entre idiomas.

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
- Los nombres en pt-BR y es de la IAB y 76 nombres de IPTC son traducciones de este proyecto. No son oficiales.
- El mismo nombre puede aparecer en dos IDs (por ejemplo, dos categorías del Perfil de Empresa con el mismo nombre en español). Cruza siempre por `id`, nunca por nombre.
- Este proyecto no tiene vínculo con Google, Shopify, IPTC ni IAB Tech Lab ni cuenta con su respaldo.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, creación de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com).

## Licencia

El código (`scripts/`) es MIT, consulta [LICENSE](LICENSE). Cada conjunto
de datos mantiene la licencia de su fuente, y las traducciones hechas por
este proyecto son CC BY 4.0. Detalles y atribuciones en
[NOTICE.md](NOTICE.md).
