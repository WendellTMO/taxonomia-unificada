# Busca complementar no IEEE Xplore e na ACM

- Data: 21/11/2026
- String: a mesma do Scopus (`busca-scopus.md`), sem filtros e sem limite de ano.
- IEEE Xplore: Command Search, sem campo indicado (All Metadata). 92 registros, exportados em `ieee-2026-11-21.csv`.
- ACM Digital Library: Advanced Search em três rodadas, uma por campo. Resumo: 7 registros. Título: 2. Palavras-chave do autor: 1. Arquivos `acm-resumo-2026-11-21.bib`, `acm-titulo-2026-11-21.bib` e `acm-palavras-chave-2026-11-21.bib`.
- Script: `busca_complementar.py`, que gera `planilha-busca-complementar.csv`.

## Resultado

| Etapa | Registros |
| --- | --- |
| Identificados (IEEE 92, ACM 10) | 102 |
| Já vistos no Scopus | 51 |
| Já vistos no snowballing | 8 |
| Novos, triados por título e resumo | 43 |
| Excluídos na triagem | 43 |
| Para leitura completa | 0 |

- Todos os 10 registros da ACM já tinham aparecido no Scopus ou no snowballing.
- Os 43 registros novos do IEEE estão fora do tema: diagnóstico de falhas em máquinas, defeitos em wafers, microsserviços, segurança em nuvem. Nenhum classifica defeitos de IaC.
- As duas bases recuperam 9 dos 20 estudos do corpus final. Juntas com o Scopus, as três bases recuperam 10. A única recuperação nova é Hassan et al. (2024), já incluído pelo snowballing.

## Leitura

A busca complementar não trouxe estudo novo. Isso reduz a ameaça de cobertura de uma busca numa base só. Os 10 estudos do corpus que nenhuma das três bases recupera vieram do corpus inicial e do snowballing, o que confirma o papel do snowballing como fonte principal.

A coluna `sugestao` traz a avaliação do modelo de linguagem (Claude), que atuou como segundo avaliador. A decisão final é do avaliador humano.
