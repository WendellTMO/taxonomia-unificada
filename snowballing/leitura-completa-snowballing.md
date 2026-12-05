# Leitura completa dos candidatos do snowballing

Leitura feita em 20/11/2026 com apoio de LLM (Claude). Os PDFs estão em `artigos/08-candidatos-snowballing/`. A decisão final é do pesquisador.

## Resumo

| OpenAlex | Estudo | Sugestão | Motivo |
| --- | --- | --- | --- |
| W4402442668 | Xu, Gao e Wei 2024, ISSTA | Incluir | Classifica 210 bugs de operators do Kubernetes por causa raiz e por impacto |
| W4415035879 | Hassan et al. 2026, ACL Findings | Incluir | Taxonomia de 9 categorias de erro em 1.517 falhas de Ansible gerado por LLM |
| W4412129645 | Sun et al. 2025, DSN-S | Incluir com ressalva | 23 padrões de falha de configuração em 4 categorias, conferidos contra tickets reais da Huawei Cloud; a base vem sobretudo da documentação |
| W4390412078 | Rahman et al. 2024, EMSE | Excluir | Só segurança; as 6 categorias dizem em que tipo de infraestrutura a fraqueza chega, sem classificar o defeito |

Com os 3 incluídos, o corpus passa de 15 para 18 estudos.

## W4402442668. An Empirical Study on Kubernetes Operator Bugs

- Referência: Xu, Gao e Wei. ISSTA 2024. DOI 10.1145/3650212.3680396. 13 páginas.
- Tipo: original.
- Tecnologia e nível: operators do Kubernetes, nível orquestrador e reconciliação de estado.
- Fonte dos dados: issues de 36 projetos de operators no GitHub; 3.049 issues filtradas até 210 bugs.
- Método de codificação: card sorting aberto; todos os bugs discutidos por todos os autores em várias rodadas. Não relata kappa.
- Causas raiz: Incorrect access control configuration (4%, 9 bugs), Incorrect CRD (9%, 20), Incorrect state observation and analysis (60%, 125) e Incorrect reconciliation (27%, 56).
- Impactos, do mais visível para o mais silencioso: Operator outage (31), Operator malfunction (42), Explicit system errors (34), Unstable state (10) e Undesired state (93). 54% dos bugs causam falha silenciosa.
- Pacote de replicação: sim (Zenodo, 10.5281/zenodo.13340387).
- Para a QP3: junto com o Mutiny, é o estudo mais forte em impacto. A metade dos bugs não gera erro visível.
- Para a análise crítica: o nível do operator fica entre o script e o orquestrador. Conversa com o Hassan et al. 2024 (reconciliação de estado) e com o BugsInKube.

## W4415035879. Large Language Models for IT Automation Tasks: Are We There Yet?

- Referência: Hassan, Salvador, Rahman e Karmaker. Findings of ACL 2026. DOI 10.18653/v1/2026.findings-acl.560. 40 páginas com apêndices.
- Tipo: original (benchmark ExITBench com taxonomia de erros).
- Tecnologia e nível: Ansible, nível código gerado por LLM.
- Fonte dos dados: 126 tarefas tiradas de posts reais do Stack Overflow; 17 LLMs; 1.517 falhas de execução.
- Método de codificação: análise qualitativa manual das falhas. O texto não informa quantos avaliadores nem concordância.
- Categorias e frequências: Attribute & Parameter (17,6%), Path (10,5%), Host (10,4%), Variable (12,3%), Template (9,0%), Module (8,6%), Logic & Compliance, Output Format e Syntax. As quatro primeiras de estado somam 42,1% (falhas de raciocínio sobre reconciliação de estado). Attribute & Parameter e Module somam 26,2% (falta de conhecimento do módulo).
- Impacto: a falha é medida pela execução (o script não leva o sistema ao estado pedido).
- Pacote de replicação: sim (artefatos do pasergroup).
- Para a análise crítica: é do grupo do Akond Rahman, o que leva o grupo a 7 de 18 estudos.

## W4412129645. KubeChecker: Detecting Configuration Bugs in Container Orchestration

- Referência: Sun, Lyu, Cui e Xu. DSN 2025, volume suplementar. DOI 10.1109/DSN-S65789.2025.00047. 7 páginas.
- Tipo: original (base de conhecimento e ferramenta).
- Tecnologia e nível: Kubernetes (Pod, Deployment e HPA), nível script.
- Fonte dos dados: 647 itens de configuração da documentação oficial, issues do Stack Overflow e do GitHub, guias da Alibaba Cloud e da Huawei Cloud.
- Método de codificação: um pesquisador avalia cada item mudando valores; os achados são discutidos entre os coautores até o consenso.
- Categorias: Resource, Probe, Security e Elasticity, com 23 padrões de falha no total.
- Frequências: não há por categoria.
- Validação externa: comparação com tickets reais da Huawei Cloud; a base cobre 76% dos tickets de configuração de microsserviços.
- Impacto: falhas de elasticidade afetam a escalabilidade e aparecem só em tempo de execução, por exemplo no autoescalonamento.
- Ressalva: a base nasce da documentação, como no S014. É o único estudo do corpus com validação em dados industriais.

## W4390412078. An Empirical Study of Task Infections in Ansible Scripts

- Referência: Rahman, Bose, Zhang e Pandita. Empirical Software Engineering, v. 29, 34, 2024. DOI 10.1007/s10664-023-10432-6. 44 páginas.
- Por que sai: trata só da propagação de fraquezas de segurança para tasks do Ansible. As 6 categorias (anti-virus, continuous integration, data storage, message broker, networking e virtualization) dizem que tipo de infraestrutura a fraqueza atinge, sem classificar o defeito.
- Diferença em relação ao Rahman et al. 2023 (TOSEM), que fica: lá as 11 categorias são tipos de misconfiguration de segurança, ou seja, classificam o defeito.
