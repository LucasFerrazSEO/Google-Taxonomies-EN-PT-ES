[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# Google Taxonomies EN PT ES

[![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg) [![Dados: ver NOTICE](https://img.shields.io/badge/Dados-ver%20NOTICE-lightgrey.svg)](NOTICE.md)

Taxonomias de categorias de produtos, de conteúdo (blog), de anúncios e de
aplicativos em **inglês (en-US)**,
**português (pt-BR)** e **espanhol (es)**, lado a lado, com o mesmo ID nos
três idiomas. Cada taxonomia vem em CSV, JSON e uma lista em texto por
idioma, pronta para usar como categorias de blog, categorias de produto de
loja virtual ou mapeamento no Merchant Center.

Criado e mantido por Lucas Ferraz, especialista em SEO e Generative Engine Optimization no Brasil, com código sob a licença MIT e a licença dos dados de cada fonte listada no NOTICE.md. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo rápido

| | |
|---|---|
| O que é | Conjunto de dados de taxonomias de categorias do Google e afins em inglês, português e espanhol, lado a lado com o mesmo ID |
| Para quem é | Editores de blog e de site de notícias, lojas virtuais, quem envia feed ao Merchant Center, desenvolvedores |
| Problema que resolve | Usar as mesmas categorias de produto ou de conteúdo em três idiomas, com um ID que liga os três |
| O que inclui | Taxonomia de produtos do Google, IAB Content Taxonomy 3.1, IPTC Media Topics, taxonomia da Shopify, verticais do Google Ads, mapeamento da Shopify para o Google e listas prontas para blog |
| Requisitos | Python 3.9+, só biblioteca padrão (só para gerar os arquivos de novo com scripts/build.py) |
| Onde roda | Arquivos estáticos em CSV, JSON e texto, o script de geração baixa cada fonte |
| Idioma do conteúdo | Inglês (en-US), português (pt-BR) e espanhol (es) |
| Superfícies relacionadas | Google Merchant Center, Google Ads, Google Cloud Natural Language, Google Play, Shopify |
| Limitações | Parte das traduções é deste projeto, não oficial |
| Licença | Código MIT, cada conjunto de dados mantém a licença da fonte, traduções deste projeto CC BY 4.0 (ver NOTICE.md) |
| Versão | v1.1.0 |
| Autor | Lucas Ferraz |
| Como citar | `Cite this repository` (`CITATION.cff`) |

## Conteúdo

- [Resumo rápido](#resumo-rápido)
- [Taxonomias](#taxonomias)
- [Mapeamentos](#mapeamentos)
- [Listas prontas para blog](#listas-prontas-para-blog)
- [Página de busca](#página-de-busca)
- [Formato dos arquivos](#formato-dos-arquivos)
- [Como usar](#como-usar)
- [Gerar os arquivos de novo](#gerar-os-arquivos-de-novo)
- [Limitações](#limitações)
- [Saiba mais](#saiba-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Autor](#autor)
- [Licença](#licença)

## Taxonomias

| Pasta | O que é | Itens | Níveis | Idiomas | Versão da fonte |
|---|---|---|---|---|---|
| [`products/google-product-taxonomy`](products/google-product-taxonomy) | Taxonomia de produtos do Google (`google_product_category` do Merchant Center) | 5.595 | 7 | en-US, pt-BR, es-ES, todos oficiais | 2021-09-21 |
| [`products/shopify-product-taxonomy`](products/shopify-product-taxonomy) | Taxonomia padrão de produtos da Shopify | 14.606 | 8 | en, pt-BR, es, todos oficiais | release v2026-11 |
| [`content/iptc-media-topics`](content/iptc-media-topics) | IPTC Media Topics, a taxonomia de assuntos do jornalismo e do mercado editorial | 1.058 temas ativos | 6 | en-US, pt-BR, es, oficiais (76 lacunas preenchidas e marcadas) | 2026-09-30 |
| [`content/iab-content-taxonomy-3.1`](content/iab-content-taxonomy-3.1) | IAB Tech Lab Content Taxonomy 3.1, usada por blogs, portais e anúncios | 704 | 4 | en oficial, pt-BR e es traduzidos por este projeto | 3.1 |
| [`content/google-cloud-natural-language-categories`](content/google-cloud-natural-language-categories) | Categorias de conteúdo do Google Cloud Natural Language (v2), as classes que a API devolve para um texto | 1.288 nós | 4 | en oficial, pt-BR e es traduzidos por este projeto | v2, novembro de 2026 |
| [`advertising/google-ads-verticals`](advertising/google-ads-verticals) | Verticais do Google Ads (categorias de produtos e serviços) | 2.558 | 6 | en oficial, pt-BR e es traduzidos por este projeto | novembro de 2026 |
| [`apps/google-play-categories`](apps/google-play-categories) | Categorias de apps e gêneros de jogos do Google Play | 50 | 2 | en, pt-BR, es oficiais | novembro de 2026 |
| [`classifications/cnae-2.3`](classifications/cnae-2.3) | CNAE 2.3, a Classificação Nacional de Atividades Econômicas (IBGE), da seção à subclasse | 2.397 | 5 | pt-BR oficial, en e es traduzidos por este projeto | 2.3 |

## Mapeamentos

| Pasta | De → para | Linhas | Fonte |
|---|---|---|---|
| [`mappings/shopify-to-google-product-taxonomy`](mappings/shopify-to-google-product-taxonomy) | Categoria da Shopify → categoria da taxonomia de produtos do Google, com o caminho do Google nos três idiomas | 14.528 | arquivo de integração da Shopify, release v2026-11 |


## Listas prontas para blog

A pasta [`blog-starter-sets`](blog-starter-sets) traz listas de categorias de blog para 15 segmentos (clínica, odontologia, advocacia, contabilidade, loja virtual, agência, restaurante, imobiliária, escola, academia, turismo, software, construção, beleza e pet), 197 categorias no total. Cada categoria tem o nome nos três idiomas, o id da IAB 3.1 e, quando cabe, o id do IPTC. Um CSV por segmento e tudo junto no `sets.json`.

## Página de busca

O `docs/index.html` é uma página de busca estática: escolha a taxonomia, digite uma palavra em qualquer um dos três idiomas e copie o id. Com o GitHub Pages ativado na pasta `docs/`, ela fica em `https://lucasferrazseo.github.io/Google-Taxonomies-EN-PT-ES/`.

Qual usar:

- **Categorias de blog ou portal de notícias:** IAB 3.1 para uma árvore curta e comercial; IPTC Media Topics para uma árvore editorial mais funda;
- **Categorias de loja ou catálogo:** taxonomia do Google se você envia feed ao Merchant Center; Shopify se quer a árvore mais detalhada e atual;
- **Anúncios e classificação de conteúdo:** verticais do Google Ads e categorias do Cloud Natural Language, as classes que o próprio Google usa para públicos e para textos;
- **Apps:** categorias do Google Play.

## Formato dos arquivos

Toda pasta tem os mesmos arquivos:

- `taxonomy.csv` e `taxonomy.json` com as colunas `id`, `parent_id`, `level`, `name_en`, `name_pt_br`, `name_es`, `path_en`, `path_pt_br`, `path_es` (e colunas extras quando a taxonomia tem);
- `en.txt`, `pt-BR.txt`, `es.txt` com um caminho completo por linha (`Nível 1 > Nível 2 > Nível 3`).

Colunas extras:

- **IPTC:** `unofficial_translation` indica os idiomas (`pt-BR`, `es`) em que o IPTC ainda não publicou o nome e este projeto preencheu a lacuna (fonte em `translations-unofficial.json`);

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
- Os nomes em pt-BR e es da IAB, das categorias do Cloud Natural Language e das verticais do Google Ads, os nomes em en e es da CNAE e 76 nomes do IPTC são traduções deste projeto. Não são oficiais.
- Ficaram de fora, com o motivo: categorias do Perfil da Empresa no Google (o Google não publica lista para baixar com licença de reuso), categorias do Google Trends (só existem por endpoint não documentado), categorias de vídeo do YouTube (a política da API limita guardar os dados), mapeamento IAB 2.x para 3.1 (a IAB Tech Lab não publica) e ISIC Rev.4 / CIIU (os termos de uso da ONU não permitem redistribuir).
- A lista do Cloud Natural Language fica em uma cópia local (`source-v2.txt`) e a do Google Play em `source.csv`, porque nenhuma das duas tem arquivo estável para baixar. Elas são atualizadas à mão.
- Um workflow mensal (`.github/workflows/rebuild.yml`) refaz os arquivos e abre um pull request quando uma fonte muda; o `scripts/diff.py` resume as diferenças.
- O mesmo nome pode aparecer em dois IDs. Cruze sempre pelo `id`, nunca pelo nome.
- Este projeto não tem vínculo com Google, Shopify, IPTC ou IAB Tech Lab nem é endossado por eles.

## Saiba mais

Esta página explica o assunto com mais profundidade.

- [Como planejar a estrutura de site para gerar leads](https://lucasferrazseo.com/blog/sites-para-empresas/estrutura-de-site/) (artigo do blog da Lucas Ferraz SEO): como planejar a estrutura do site, os tipos de página e a ligação entre elas.

## Repositórios relacionados

Outros repositórios de código aberto do mesmo autor:

- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): Modelos de JSON-LD para negócios e publishers brasileiros.
- [structured-data-json-ld](https://github.com/LucasFerrazSEO/structured-data-json-ld): Modelos de JSON-LD organizados por tipo de site e de página, cada um com um @graph completo.
- [keyword-density-report](https://github.com/LucasFerrazSEO/keyword-density-report): CLI de densidade de palavra-chave e n-gramas mais frequentes, ajustada para o português do Brasil.
- [free-open-source-seo-tools](https://github.com/LucasFerrazSEO/free-open-source-seo-tools): Lista conferida de ferramentas de SEO gratuitas e de código aberto por tarefa, com licença e limites.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O código (`scripts/`) é MIT, veja o [LICENSE](LICENSE). Cada conjunto de
dados mantém a licença da fonte, e as traduções feitas por este projeto
são CC BY 4.0. Detalhes e atribuições no [NOTICE.md](NOTICE.md).
