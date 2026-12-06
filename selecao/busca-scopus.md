# Registro da busca no Scopus

- Data: 20/11/2026
- Acesso: rede da UFCG
- Campo: TITLE-ABS-KEY, sem limite de ano

```
TITLE-ABS-KEY(("infrastructure as code" OR iac OR terraform OR ansible OR puppet OR kubernetes OR helm) AND (defect* OR bug* OR fault* OR misconfiguration*) AND (taxonomy OR categor* OR classif*))
```

## Resultado

- Total: 150 registros, todos exportados.
- Nenhum filtro foi aplicado. Com 150 registros, a triagem pelo título resolve o ruído de outras áreas ("Angelman syndrome", "internal auditory canal", soja IAC-100), então o filtro de área deixou de ser necessário.
- Arquivo bruto: `scopus-2026-11-20.csv` (com resumo).

## Recuperação do corpus inicial

A busca recuperou 6 dos 12 estudos do corpus inicial (50%).

| Estudo | Recuperado |
| --- | --- |
| Rahman et al. 2020 (ICSE) | Sim |
| Oliveira et al. 2025 (ESEM) | Sim |
| Zhang et al. 2026 (TSE) | Sim |
| Zhang et al. 2023 (ICSA-C) | Sim |
| Rahman et al. 2023 (TOSEM) | Sim |
| Hassan e Rahman 2022 (ICST) | Sim |
| Drosos et al. 2024 (OOPSLA) | Não |
| Ribeiro e Neves 2026 (REIC) | Não |
| Hassan et al. 2024 (FSE) | Não |
| Mendis et al. 2024 (SEA4DQ) | Não |
| Nekrasov et al. 2026 (TOSEM) | Não |
| Zhang et al. 2026 (FSE) | Não |

O motivo de cada ausência ainda não foi conferido. As causas possíveis são o veículo fora do Scopus (REIC) ou um resumo sem os termos do terceiro bloco da string. Esse resultado justifica o snowballing como fonte principal e deve aparecer nas ameaças à validade.

## Pré-triagem pelo título

A coluna `sugestao` de `planilha-selecao.csv` foi gerada por `montar_planilha.py`. As sugestões são a avaliação do modelo de linguagem (Claude), que atuou como segundo avaliador: pelo título para os 120 fora do tema e pelo resumo para os 24 que tratam de IaC ou configuração. A decisão final de cada registro é do avaliador humano.

| Sugestão | Registros |
| --- | --- |
| Já no corpus | 6 |
| Leitura completa | 7 |
| Excluir (revisão, usar na fundamentação) | 5 |
| Excluir | 132 |
