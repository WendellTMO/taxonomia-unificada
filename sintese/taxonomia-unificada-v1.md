# Taxonomia unificada de defeitos em IaC, versão 1

Gerada a partir de 20 estudos e 160 categorias extraídas, seguindo `regras-mapeamento.md`. Revisada pelo avaliador humano em 20/11/2026 (`revisao-mapeamento.md`, rodadas 1 a 3). Os números saem de `sintese.py`; o rastreio de cada categoria de origem está em `mapeamento.csv`.

## Números do mapeamento

| Eixo | Categorias de origem |
| --- | --- |
| Tipo de defeito (entram no mapeamento) | 129 |
| Efeito (sintoma, falha, impacto, consequência, gravidade) | 20 |
| Outra dimensão (componente, campo, causa no LLM, grupo genérico) | 11 |

- Fora as duas taxonomias da linhagem do Gang of Eight (Rahman et al. 2020 e Oliveira et al. 2025), restam 113 categorias de tipo de defeito.
- 78 delas (69%) couberam inteiras nas oito categorias do Gang of Eight.
- 35 (31%) pediram ao menos uma das 11 categorias novas.
- Seis categorias de origem têm dois destinos, porque o próprio estudo junta dois tipos de defeito.

## Como contar os estudos

O Gang of Eight e a replicação (Oliveira et al. 2025) usam as mesmas categorias por desenho. Por isso contam como **uma fonte** (uma linhagem). "Fontes" é o número que decide se uma categoria é compartilhada ou específica. "Estudos" mostra o número bruto.

## Categorias

Ordem: as oito do Gang of Eight, depois as novas por número de fontes. Toda categoria com subcategorias tem subcategorias que cobrem todos os seus defeitos.

| Categoria | Origem | Definição | Subcategorias | Fontes | Estudos | Níveis |
| --- | --- | --- | --- | --- | --- | --- |
| Configuration Data | Gang of Eight | Valor de configuração errado no artefato | Storage; File System; Network; Credential; Cache; Operating System and Software; Resource Arguments | 10 | 11 | 6 |
| Security | Gang of Eight | Configuração ou código que viola confidencialidade, integridade ou disponibilidade | Access Control and Privileges; Secrets and Sensitive Data; Insecure Communication | 11 | 12 | 4 |
| Syntax | Gang of Eight | Violação da sintaxe ou do estilo da linguagem | Nenhuma | 8 | 9 | 4 |
| Idempotency | Gang of Eight (ampliada) | O artefato não leva o sistema ao estado desejado de forma estável: execuções repetidas mudam o sistema, ou o estado atual é lido, comparado ou reconciliado de forma errada | Non-idempotence; State Inference; Reconciliation Logic; Inventory | 8 | 9 | 6 |
| Service | Gang of Eight | Provisionamento ou disponibilidade errada de serviços e recursos | Resource Allocation; Health Probes; Scheduling and Scaling; Panic | 7 | 8 | 2 |
| Dependency | Gang of Eight | Artefato necessário ausente, errado ou fora de ordem | Missing or Wrong Artifact; Ordering | 6 | 7 | 3 |
| Conditional | Gang of Eight | Lógica ou valor de condição errado | Nenhuma | 3 | 4 | 2 |
| Documentation | Gang of Eight | Informação errada em comentário ou documentação | Nenhuma | 1 | 2 | 1 |
| Tool and API Misuse | Nova | Uso errado de módulo, recurso, API ou construção da ferramenta | Nenhuma | 6 | 6 | 4 |
| Compatibility and Versioning | Nova | Versão, plataforma ou recurso obsoleto não tratado | Nenhuma | 5 | 5 | 3 |
| Resilience and Error Handling | Nova | Falta de tratamento para falha, concorrência ou término abrupto | Nenhuma | 4 | 4 | 3 |
| Input Handling | Nova | O código do módulo ou do controller trata mal ou não valida os parâmetros e campos que recebe | Nenhuma | 3 | 3 | 2 |
| Referencing | Nova | Referência errada a outro objeto, variável, caminho ou namespace | Nenhuma | 2 | 2 | 2 |
| Templating | Nova | Template gera arquivo de configuração errado | Nenhuma | 2 | 2 | 2 |
| System Interaction | Nova | Comando ou operação errada sobre o sistema alvo | Nenhuma | 2 | 2 | 2 |
| Intent Misalignment | Nova | Artefato válido que não faz o que foi pedido | Nenhuma | 2 | 2 | 1 |
| Auxiliary | Nova (específica) | Defeito em funções auxiliares da reconciliação | Nenhuma | 1 | 1 | 1 |
| Performance | Nova (específica) | Execução mais lenta que o necessário | Nenhuma | 1 | 1 | 1 |
| Logging | Nova (específica) | Log demais, de menos ou duplicado | Nenhuma | 1 | 1 | 1 |

De onde vêm as subcategorias:

- **Configuration Data:** as cinco primeiras vêm do Gang of Eight e da replicação. Operating System and Software vem do Hassan 2022. Resource Arguments reúne os argumentos do próprio recurso de IaC, definidos pelo schema do provider ou do módulo (Nasiri, estudos de LLM e Zhang TSE).
- **Idempotency:** Non-idempotence é a Idempotency original. As outras três vêm do Hassan 2024, do Xu 2024, do Drosos 2024, do BugsInKube, do Hassan 2026 e do Knative. A ampliação segue o agrupamento "Idempotency & State Management" de El Hayani et al. (2027) e o tratamento conjunto de convergência e idempotência de Hanappi et al. (2016).
- **Service:** Resource Allocation e Panic vêm da replicação. Panic também tem apoio no KubeChecker, que estuda defeitos latentes que só aparecem em tempo de execução. Health Probes e Scheduling and Scaling vêm do Zhang TSE, do KubeChecker e do Knative.

## Achados para os resultados

- **QP1, o que se repete.** Security (11 fontes) e Configuration Data (10) são as mais recorrentes.
- **QP1, o que atravessa todos os níveis.** Configuration Data e Idempotency estão nos seis níveis. No caso de Idempotency, isso só acontece com a definição ampliada.
- **QP1, o que o Gang of Eight não cobre.** Duas categorias novas têm cinco ou mais fontes: Tool and API Misuse (6) e Compatibility and Versioning (5).
- **QP1, o que o Gang of Eight tem e ninguém mais repete.** Documentation só aparece na linhagem do Gang of Eight. Nenhuma das outras 18 taxonomias tem uma categoria de documentação.
- **QP2, código de módulos e controllers.** Input Handling aparece no ecossistema (Drosos) e no orquestrador (Bo et al. e Knative). É um defeito do código que implementa a ferramenta. O script do usuário pode estar correto.
- **QP2, código gerado por LLM.** Intent Misalignment só aparece nesse nível. Os três estudos de LLM têm categorias em Configuration Data e em Syntax.
- **QP2, específicas.** Auxiliary (reconciliação de estado), Performance e Logging (scripts de teste) têm uma fonte só.
- **QP2, Kubernetes.** Service aparece em 6 dos 9 estudos de Kubernetes e em nenhum de Ansible.

## Impacto (QP3)

A única matriz quantitativa categoria × consequência é a de Zhang et al. (2026, TSE), com 719 defeitos de Kubernetes. Somada por categoria unificada (`matriz-categoria-consequencia.csv`); quando a categoria de origem tem dois destinos, as consequências ficam com o primeiro, porque o estudo não as separa:

| Categoria | Defeitos | Outage | Crash | Operação incorreta |
| --- | --- | --- | --- | --- |
| Service | 44 | 36% | 11% | 11% |
| Configuration Data | 181 | 30% | 38% | 13% |
| Dependency | 105 | 28% | 6% | 44% |
| Tool and API Misuse | 59 | 27% | 24% | 10% |
| Compatibility and Versioning | 58 | 26% | 29% | 22% |
| Referencing | 140 | 21% | 25% | 26% |
| Conditional | 40 | 15% | 32% | 2% |
| Security | 92 | 13% | 2% | 68% |

- Service tem a maior proporção de indisponibilidade: 36% dos defeitos levam a outage.
- Configuration Data concentra os crashes (38%), e Security concentra as operações incorretas (68%).

Os outros estudos relatam impacto sem cruzar com categoria, e entram de forma qualitativa:

- Barletta et al. (2024): erro humano de configuração causou 33 de 81 incidentes reais, e 15 dos 81 derrubaram o cluster inteiro.
- Xu et al. (2024): 54% dos bugs de operators (Idempotency, no nível de reconciliação) causam falha silenciosa, sem erro visível.
- Bo et al. (2025): a falta de validação de campos (Input Handling) permite escalada de privilégio no cluster.
- Goodwin et al. (2023): bugs de autoscaling (Service) levam a indisponibilidade ou a consumo excessivo de recursos.
- Drosos et al. (2024): 37% dos bugs aparecem como falha ao configurar o sistema e 27% deixam o sistema mal configurado.
- Mendis et al. (2024): 71.5% dos playbooks abertos não executam como estão.

## Limites desta versão

- O mapeamento foi feito pelo avaliador humano, com o modelo de linguagem como segundo avaliador e sem um segundo avaliador humano.
- A contagem por fonte pesa igual uma taxonomia de 4 categorias e uma de 15.
- A matriz de impacto quantitativa vem de um estudo só, de Kubernetes.
- Resource Arguments reúne 11 categorias de origem e é a subcategoria menos específica.
