[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, cursos
gratuitos novos publicados por um emissor, cursos renomeados ou
encerrados e novas versões de idioma são bem-vindos pelas
[Issues do GitHub](https://github.com/LucasFerrazSEO/cursos-gratuitos-seo-marketing-digital/issues)
ou por pull request.

## Critérios de inclusão

Um curso entra na lista só se tudo isto for verdade:

1. Trata de **SEO, IA generativa, analytics, anúncios, redes sociais,
   conteúdo ou marketing digital**.
2. É publicado pela **empresa dona do produto ou da plataforma** (Google,
   Microsoft, Meta, HubSpot, Semrush e afins) ou por um **órgão
   público**. Cursos de agências, consultores e marketplaces de cursos
   não são aceitos.
3. O curso é **gratuito**, e a página oficial diz isso. Curso com
   conteúdo gratuito e prova paga entra só pelo curso, com a prova
   anotada, ou vai para "Avaliados e deixados de fora".
4. Carga horária, certificado e validade podem ser lidos **na página do
   próprio emissor**. O que a página não diz fica registrado como não
   informado.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- o nome do curso e o emissor;
- o link oficial, em todas as versões de idioma que você conhece;
- o que mudou (preço, carga horária, certificado, validade,
  encerramento) e a página oficial que diz isso.

## Pull requests

1. Edite só o `data/cursos.json`. As tabelas dos READMEs e os CSVs são
   gerados.
2. Use um `id` novo em kebab-case para curso novo. Ids existentes não
   mudam.
3. Escreva toda observação nas três línguas (`pt`, `en`, `es`), sem o
   caractere `|`.
4. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   alterar.

## Regras para as observações

- Diga o que a página oficial diz. Não complete lacunas com sites de
  terceiros.
- Não prometa emprego, posição no Google nem outro resultado por causa
  de um certificado.
- Sem links de afiliado, agência ou consultor.
