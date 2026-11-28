[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# Google Taxonomies EN PT ES

[![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg) [![Dados: ver NOTICE](https://img.shields.io/badge/Dados-ver%20NOTICE-lightgrey.svg)](NOTICE.md)

Taxonomias de categorias de produtos, de conteúdo (blog) e do Perfil da
Empresa no Google (antigo Google Meu Negócio) em **inglês (en-US)**,
**português (pt-BR)** e **espanhol (es)**, lado a lado, com o mesmo ID nos
três idiomas. Cada taxonomia vem em CSV, JSON e uma lista em texto por
idioma, pronta para usar como categorias de blog, categorias de produto de
loja virtual, mapeamento no Merchant Center ou pesquisa de categorias do
Perfil da Empresa.

## Conteúdo

- [Taxonomias](#taxonomias)
- [Formato dos arquivos](#formato-dos-arquivos)
- [Como usar](#como-usar)
- [Gerar os arquivos de novo](#gerar-os-arquivos-de-novo)
- [Limitações](#limitações)
- [Autor](#autor)
- [Licença](#licença)

## Taxonomias

| Pasta | O que é | Itens | Níveis | Idiomas | Versão da fonte |
|---|---|---|---|---|---|
| [`products/google-product-taxonomy`](products/google-product-taxonomy) | Taxonomia de produtos do Google (`google_product_category` do Merchant Center) | 5.595 | 7 | en-US, pt-BR, es-ES, todos oficiais | 2021-09-21 |
| [`products/shopify-product-taxonomy`](products/shopify-product-taxonomy) | Taxonomia padrão de produtos da Shopify | 14.606 | 8 | en, pt-BR, es, todos oficiais | release v2026-11 |
| [`content/iptc-media-topics`](content/iptc-media-topics) | IPTC Media Topics, a taxonomia de assuntos do jornalismo e do mercado editorial | 1.058 temas ativos | 6 | en-US, pt-BR, es, oficiais (76 lacunas preenchidas e marcadas) | 2026-09-30 |
| [`content/iab-content-taxonomy-3.1`](content/iab-content-taxonomy-3.1) | IAB Tech Lab Content Taxonomy 3.1, usada por blogs, portais e anúncios | 704 | 4 | en oficial, pt-BR e es traduzidos por este projeto | 3.1 |
| [`local/google-business-profile-categories`](local/google-business-profile-categories) | Categorias do Perfil da Empresa no Google, pelo `gcid` | 4.047 | plana | en, pt-BR, es (Espanha) e es-419 (América Latina) | listas de terceiros, novembro de 2026 |

Qual usar:

- **Categorias de blog ou portal de notícias:** IAB 3.1 para uma árvore curta e comercial; IPTC Media Topics para uma árvore editorial mais funda;
- **Categorias de loja ou catálogo:** taxonomia do Google se você envia feed ao Merchant Center; Shopify se quer a árvore mais detalhada e atual;
- **Negócio local:** categorias do Perfil da Empresa, para escolher a categoria principal e as secundárias e comparar os nomes entre idiomas.

## Formato dos arquivos

Toda pasta tem os mesmos arquivos:

- `taxonomy.csv` e `taxonomy.json` com as colunas `id`, `parent_id`, `level`, `name_en`, `name_pt_br`, `name_es`, `path_en`, `path_pt_br`, `path_es` (e colunas extras quando a taxonomia tem);
- `en.txt`, `pt-BR.txt`, `es.txt` com um caminho completo por linha (`Nível 1 > Nível 2 > Nível 3`).

Colunas extras:

- **IPTC:** `unofficial_translation` indica os idiomas (`pt-BR`, `es`) em que o IPTC ainda não publicou o nome e este projeto preencheu a lacuna (fonte em `translations-unofficial.json`);
- **Perfil da Empresa:** `name_es_419` (espanhol da América Latina) e `group_en` (grupo de setor, do conjunto de dados da lobstr.io), mais o `es-419.txt`.

As traduções da IAB ficam em [`content/iab-content-taxonomy-3.1/translations.json`](content/iab-content-taxonomy-3.1/translations.json).

## Como usar

Python, achar uma categoria de produto do Google nos três idiomas:

```python
import csv

with open("products/google-product-taxonomy/taxonomy.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["id"] == "499919":
            print(row["path_en"], "|", row["path_pt_br"], "|", row["path_es"])
```

Linha de comando, listar o primeiro nível da IAB em português:

```bash
grep -v " > " content/iab-content-taxonomy-3.1/pt-BR.txt
```

URL do arquivo bruto, para carregar direto do GitHub:

```
https://raw.githubusercontent.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES/main/content/iab-content-taxonomy-3.1/taxonomy.csv
```

## Gerar os arquivos de novo

O `scripts/build.py` baixa todas as fontes e refaz todas as pastas só com a
biblioteca padrão do Python.

```bash
python scripts/build.py                    # tudo
python scripts/build.py --only google      # uma taxonomia
python scripts/build.py --cache raw/       # guarda os downloads para a próxima vez
```

O servidor do IPTC limita requisições automáticas; use `--cache` quando for
rodar o script mais de uma vez.

## Limitações

- A taxonomia de produtos do Google não muda desde 2021-09-21. O Merchant Center continua aceitando, mas tipos de produto novos podem faltar.
- O Google não publica lista oficial baixável das categorias do Perfil da Empresa. A lista daqui vem de listas de terceiros (ver [NOTICE](NOTICE.md)) e pode divergir do que o Google mostra em cada país. Confirme sempre a categoria dentro do Perfil da Empresa antes de escolher.
- Os nomes em pt-BR e es da IAB e 76 nomes do IPTC são traduções deste projeto. Não são oficiais.
- O mesmo nome pode aparecer em dois IDs (por exemplo, duas categorias do Perfil da Empresa com o mesmo nome em espanhol). Cruze sempre pelo `id`, nunca pelo nome.
- Este projeto não tem vínculo com Google, Shopify, IPTC ou IAB Tech Lab nem é endossado por eles.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com).

## Licença

O código (`scripts/`) é MIT, veja o [LICENSE](LICENSE). Cada conjunto de
dados mantém a licença da fonte, e as traduções feitas por este projeto
são CC BY 4.0. Detalhes e atribuições no [NOTICE.md](NOTICE.md).
