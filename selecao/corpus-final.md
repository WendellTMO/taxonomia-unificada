# Corpus final

Decisões confirmadas pelo pesquisador em 20/11/2026. Total: 20 estudos.

## Incluídos

| ID | Estudo | Veículo | Origem |
| --- | --- | --- | --- |
| C01 | Rahman et al. 2020 (Gang of Eight) | ICSE | Corpus inicial |
| C02 | Oliveira et al. 2025 | ESEM | Corpus inicial |
| C03 | Zhang et al. 2026 (Configuration Defects in Kubernetes) | TSE | Corpus inicial |
| C04 | Drosos et al. 2024 | OOPSLA | Corpus inicial |
| C05 | Ribeiro e Neves 2026 | REIC | Corpus inicial |
| C06 | Hassan et al. 2024 (State Reconciliation Defects) | FSE | Corpus inicial |
| C07 | Mendis et al. 2024 | SEA4DQ (FSE) | Corpus inicial |
| C08 | Nekrasov et al. 2026 | TOSEM | Corpus inicial |
| C09 | Zhang et al. 2026 (DPIaC-Eval) | FSE | Corpus inicial |
| C10 | Rahman et al. 2023 (Kubernetes manifests) | TOSEM | Corpus inicial |
| C11 | Hassan e Rahman 2022 (As Code Testing) | ICST | Corpus inicial |
| S009 | Barletta et al. 2024 (Mutiny) | DSN | Scopus |
| S014 | Nasiri et al. 2025 | CCIS | Scopus |
| S085 | Ghorab et al. 2026 | AIware | Scopus |
| S134 | Mahathevan et al. 2024 (BugsInKube) | APSEC | Scopus |
| W4402442668 | Xu et al. 2024 (Kubernetes Operator Bugs) | ISSTA | Snowballing |
| W4415035879 | Hassan et al. 2026 (ExITBench) | ACL Findings | Snowballing |
| W4412129645 | Sun et al. 2025 (KubeChecker) | DSN-S | Snowballing |
| W7125925649 | Bo et al. 2025 (Resource Injection Vulnerabilities) | ASE | Segunda leitura da triagem |
| W4368408077 | Goodwin, Quinn e Kuper 2023 (Knative Serving) | SESAME | Segunda leitura da triagem |

## Casos de fronteira

| Estudo | Decisão | Motivo |
| --- | --- | --- |
| Rahman et al. 2023 (TOSEM) | Fica | O critério exclui "só segurança, sem classificação de defeitos"; o estudo traz 11 categorias de misconfiguration |
| Mendis et al. 2024 (SEA4DQ) | Fica | Tem exatamente 4 páginas; o critério exclui menos de 4 |
| Zhang et al. 2023 (ICSA-C) | Sai | Tem 3 páginas |

## Excluídos na leitura completa

| Estudo | Origem | Motivo |
| --- | --- | --- |
| Zhang et al. 2023 (ICSA-C) | Corpus inicial | Menos de 4 páginas |
| Ghorab e Saied 2025 (CLOUD) | Scopus (S022) | Versão anterior do S085 |
| Rahman 2018 (ICST, Anti-Patterns) | Scopus (S016) | Menos de 4 páginas |
| Begoug et al. 2025 (TSC) | Scopus (S115) | Classifica motivos de atualização, sem defeitos |
| Rahman et al. 2024 (EMSE, task infections) | Snowballing | Só segurança; não classifica o defeito |
| Static Analysis Alerts for Terraform (SecDev 2023) | Segunda leitura | Classifica alertas de ferramenta, sem confirmar defeitos |
| Agyekum e Santos 2026 (ESEM) | Segunda leitura | Classifica mudanças de código ligadas a alertas, sem classificar o defeito |

## Ressalvas que vão para o artigo

- S014: extração feita pelos slides e pelo resumo; o texto completo não foi obtido.
- S134: a classificação é por componente e diz pouco sobre o tipo do defeito.
- KubeChecker: a base vem sobretudo da documentação.
- Knative: as categorias misturam princípio violado, componente e causa raiz.
- Gang of Eight e Oliveira et al. 2025 contam como uma linhagem nas contagens de estudos da síntese.
