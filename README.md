# Pacote de replicação

Revisão sistemática "Rumo a uma Taxonomia Unificada de Defeitos em Infraestrutura como Código".
Este pacote refaz as análises do artigo e mostra de onde vem cada número.

## Execução

Requisito: Python 3.9 ou mais recente. Os scripts usam apenas a biblioteca padrão do Python, por isso não há pacotes a instalar. Na pasta do pacote:

```bash
python3 reproduzir.py
```

No Windows, use `py reproduzir.py`. O comando refaz a síntese, as análises de sensibilidade e os dados das figuras.
No fim, ele confere sete números do artigo e escreve "Tudo confere com o artigo".

Também é possível executar com Docker, sem Python instalado:

```bash
docker build -t taxonomia .
docker run --rm taxonomia
```

A imagem fixa o Python 3.14.4 por digest, por isso o ambiente é o mesmo em qualquer máquina.

## Correspondência com o artigo

Os arquivos `.csv` abrem em qualquer editor de planilhas. Os arquivos `.md` abrem em qualquer editor de texto ou diretamente no GitHub.

| No artigo | Arquivo |
| --- | --- |
| Buscas no Scopus, no IEEE Xplore, na ACM e no OpenAlex (Seção 4.2) | `selecao/busca-scopus.md`, `selecao/busca-complementar.md` e `selecao/busca-openalex-ampliada.csv` |
| Triagem e leitura completa do Scopus (Seção 4.4) | `selecao/planilha-selecao.csv` e `selecao/leitura-completa-scopus.md` |
| Snowballing e segunda leitura (Seções 4.5 e 4.6) | `snowballing/planilha-snowballing.csv`, `snowballing/registro-snowballing.md` e `snowballing/rodada2/candidatos-rodada2.csv` |
| Estudos do corpus (Tabela A1) | `extracao/extracao-estudos.csv` |
| Categorias extraídas de cada estudo | `extracao/extracao-categorias.csv` |
| Regras e mapeamento de cada categoria (Seção 4.8) | `sintese/regras-mapeamento.md` e `sintese/mapeamento.csv` |
| Três rodadas de revisão do mapeamento | `sintese/revisao-mapeamento.md` |
| Taxonomia unificada (Tabela 4) | `sintese/taxonomia-unificada-v1.md` |
| Categorias por nível e por tecnologia (Tabelas 5 e 6 e Figura A1) | `sintese/matriz-categoria-nivel.csv` e `sintese/matriz-categoria-tecnologia.csv` |
| Consequências dos defeitos (Tabela 7 e Figura A2) | `sintese/matriz-categoria-consequencia.csv` |
| Análises de sensibilidade (Seção 5.5 e Tabela A3) | `sintese/sensibilidade.md` |
| Análise crítica (Seção 6.1) | `sintese/analise-critica.md` |
| Pontuação de qualidade (Seção 6.1 e Tabela A4) | `sintese/qualidade.py` e `sintese/qualidade.csv` |
| Concordância da triagem (Seção 4) | `selecao/concordancia.py`, `selecao/concordancia-amostra.csv` e `selecao/concordancia-chave.csv` |
| Comparação com El Hayani et al. (Seção 6.2 e Tabela A5) | `sintese/comparacao-el-hayani.md` |
| Figuras 1, 2, A1 e A2 | `figuras/`, com o número da figura no nome de cada arquivo |
| Os 20 estudos com DOI e todas as referências do artigo | `referencias.md` |

Os estudos aparecem nas planilhas por identificadores: C01 a C11 para o corpus inicial, S para os registros do Scopus e W para os registros do OpenAlex. A tabela no início de `referencias.md` liga cada identificador ao estudo e ao seu DOI.

## Repetição da coleta (opcional)

Esta etapa precisa de acesso à internet.

- O snowballing pode ser refeito com `python3 snowballing/snowballing_openalex.py`, seguido de `python3 snowballing/triagem_snowballing.py`. Como o OpenAlex é atualizado continuamente, uma coleta nova pode trazer registros diferentes. As respostas usadas na revisão, coletadas em 20/11/2026, estão em `snowballing/brutos/`. A segunda rodada, coletada em 21/11/2026 a partir dos 5 estudos incluídos depois da primeira, pode ser refeita com `python3 snowballing/snowballing_rodada2.py` e tem as respostas em `snowballing/rodada2/brutos/`.
- A planilha do Scopus pode ser refeita com uma exportação nova, com a coluna Abstract, e `python3 selecao/montar_planilha.py <exportacao.csv>`. A string de busca está em `selecao/busca-scopus.md`.
- A busca no OpenAlex com os termos que a string do Scopus não cobria pode ser refeita com `python3 selecao/busca_openalex_ampliada.py`. A triagem dela está em `selecao/busca-openalex-ampliada.csv`.
- As buscas no IEEE Xplore e na ACM estão descritas em `selecao/busca-complementar.md`, com o nome de cada arquivo a salvar antes de executar `python3 selecao/busca_complementar.py`.

## Decisões e segundo avaliador

- A seleção, a extração e a síntese foram feitas pelo avaliador humano.
- A coluna `sugestao` das planilhas de triagem traz a avaliação do modelo de linguagem (Claude), que atuou como segundo avaliador.
- As colunas que começam com `decisao` e a coluna `justificativa` trazem a decisão final, que é humana.
- Nenhum registro existente apenas no arXiv entrou no corpus. A verificação está em `snowballing/arxiv-verificacao.csv`.

## Itens não incluídos

- Os PDFs dos estudos e as exportações do Scopus, do IEEE Xplore e da ACM, com seus resumos, que têm direitos das editoras. Cada estudo tem DOI em `referencias.md`.

Os resumos dos candidatos do snowballing vêm do OpenAlex e ficam em `snowballing/`, porque a regra de triagem por termos de IaC depende deles.

## Licença

Os scripts estão sob a licença MIT. Os dados e os textos estão sob a licença CC BY 4.0. O texto das duas está em `LICENSE`.
