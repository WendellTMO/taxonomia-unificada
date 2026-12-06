# Análise crítica das taxonomias

Base: os 20 estudos do corpus final (`extracao/extracao-estudos.csv`) e o mapeamento (`mapeamento.csv`). Cada ponto traz o número que o sustenta.

## 1. Concentração em um grupo de pesquisa

- 7 dos 20 estudos (35%) têm Akond Rahman como autor: C01, C03, C06, C07, C10, C11 e Hassan et al. 2026.
- O segundo grupo com mais de um estudo é o da JADS (Tamburri e Kumara), com 2: Nekrasov et al. 2026 e Nasiri et al. 2025.
- Os outros 11 estudos vêm de 11 grupos diferentes.
- Consequência: parte da convergência entre categorias pode refletir o mesmo vocabulário de um grupo. O Zhang et al. 2026 (TSE), o Hassan e Rahman 2022 e o Hassan et al. 2024 reaproveitam nomes do Gang of Eight (Conditional, Dependency, Idempotency e Security).
- Limite: a concentração pode vir do ponto de partida da revisão, que começou pelo Gang of Eight. A busca no Scopus, o snowballing e a segunda leitura trouxeram 9 estudos, e 8 deles são de outros grupos.

## 2. Fonte dos dados

| Fonte | Estudos |
| --- | --- |
| Commits ou issues de projetos abertos | 11 (C01, C02, C03, C04, C05, C06, C11, S134, Xu, Knative, Sun 2025) |
| Saída de LLM | 3 (C08, C09, Hassan 2026) |
| Documentação das ferramentas | 2 (S014, Sun 2025) |
| Manifestos analisados estaticamente | 1 (C10) |
| Posts do Stack Overflow | 1 (S085) |
| Execução de scripts | 1 (C07) |
| Incidentes publicados por empresas | 1 (S009) |
| Bases de vulnerabilidades (CVE) | 1 (Bo et al. 2025) |

Um estudo pode pertencer a mais de um grupo. Sun et al. 2025 combinam documentação e issues e aparecem nos dois grupos.

- Só 2 estudos usam dados de empresas: o Oliveira et al. 2025 (VTEX e Nubank) e o Sun et al. 2025 (tickets da Huawei Cloud).
- Dois estudos constroem a taxonomia a partir da documentação, sem observar defeitos reais: o Nasiri et al. 2025 e, em boa parte, o Sun et al. 2025.
- Os estudos de commits e issues dependem de palavras-chave para achar defeitos. O que não é descrito como "fix" ou "bug" no commit fica de fora.

## 3. Rigor da codificação

| Situação | Estudos |
| --- | --- |
| Dois avaliadores com concordância medida (kappa ou Krippendorff) | 6 (C01, C02, C03, C06, C10, C11) |
| Mais de um avaliador, com consenso sem medida | 5 (C04, C08, S085, Xu, Bo et al. 2025) |
| Um avaliador, codificação automática ou não informado | 9 (C05, C07, C09, S009, S014, S134, Sun 2025, Hassan 2026, Knative) |

- 9 dos 20 estudos não informam como chegaram às categorias com mais de uma pessoa.
- Dois dos três estudos de código gerado por LLM estão no último grupo. No Nekrasov 2026, o primeiro autor codificou e o segundo e o terceiro revisaram, sem medir concordância (conferido no PDF em 21/11).
- Dois estudos relatam concordância inicial baixa e chegam a 1.0 depois de discutir: o Rahman 2023 (Krippendorff 0.45) e o Hassan 2024, na etapa de identificar defeitos (0.62). Concordância obtida por discussão mede o consenso final. O valor inicial mede a codificação independente, que começou baixa. O Hassan 2024 relata ainda 0.81 na codificação independente das categorias.
- O Ribeiro e Neves 2026 agrupa commits por algoritmo, e o maior grupo (74.86%) é manutenção genérica sem tipo de defeito.

## 4. Validação externa e replicação

- 9 estudos não têm nenhuma validação externa da taxonomia: C07, C08, C11, S014, S085, Xu, Hassan 2026, Bo et al. 2025 e Knative.
- Só o Gang of Eight passou por survey com praticantes (66 respostas, taxa de 8.8%).
- O Gang of Eight é a única taxonomia replicada (Oliveira et al. 2025). Nenhuma das outras 18 foi replicada.
- 16 estudos indicam pacote de replicação no próprio artigo. Os outros 4 não indicam (Mendis et al., Ghorab et al., Sun et al. e Nasiri et al.).

## 5. Nomes diferentes para a mesma coisa

Número de nomes distintos nas taxonomias de origem para cada categoria unificada:

| Categoria unificada | Nomes distintos |
| --- | --- |
| Security | 20 |
| Configuration Data | 18 |
| Service | 15 |
| Idempotency | 13 |
| Syntax | 9 |
| Tool and API Misuse | 8 |

- O mesmo defeito de valor de configuração aparece como Configuration Data, Configuration, Data Fields, Attribute & Parameter, Schema, Illegal Value, Missing Value e outros.
- A leitura do estado aparece como State Inquiry (Hassan 2024), State Handling (Drosos) e Incorrect state observation and analysis (Xu).
- Sem um vocabulário comum, a comparação direta de frequências entre estudos fica impossível. É o problema que a taxonomia unificada ataca.

## 6. As taxonomias misturam dimensões

- 31 das 160 categorias extraídas (19%) descrevem outra coisa que o tipo do defeito: sintoma, falha, impacto, gravidade, componente ou causa dentro do LLM.
- Seis estudos têm mais de uma dimensão na mesma taxonomia: Drosos (sintoma e causa), Mutiny (falta e falha), Xu (causa e impacto), BugsInKube (tipo, componente e gravidade), Nekrasov (onde o erro aparece e que falha do LLM o explica) e Bo et al. (causa e campo vulnerável). O Knative mistura princípio violado, componente e causa raiz numa lista só.
- Mesmo dentro de uma dimensão, os critérios de divisão variam. O Gang of Eight divide Configuration Data por domínio (storage, network), e os estudos de LLM dividem os erros de valor pelo tipo (valor ausente, argumento não permitido).

## 7. Frequências e impacto pouco comparáveis

- Cada estudo mede frequência de um jeito: proporção de commits (C01, C02), contagem de defeitos (C03, C06, C10), proporção de falhas de execução (estudos de LLM) ou proporção de posts (S085).
- Só um estudo cruza categoria com consequência (Zhang et al. 2026, TSE). Os outros relatam impacto em separado, quando relatam.
- A gravidade, quando existe, vem de fontes diferentes: das regras das ferramentas (S085), da issue (S134) ou da escala do próprio estudo (S009).

## 8. Cobertura de tecnologia e tempo

- 16 dos 20 estudos são de 2024 a 2026. A área cresceu rápido e quase toda a evidência é recente.
- Kubernetes tem 9 estudos e Ansible tem 6. Chef aparece só no Drosos, e CloudFormation só no Zhang et al. 2026 (FSE).
- Pulumi e os CDKs só aparecem no Oliveira et al. 2025.

## Recomendações para estudos futuros

1. Relatar a concordância da codificação independente, antes da discussão.
2. Separar na taxonomia o tipo do defeito, o sintoma e o impacto.
3. Cruzar categoria com consequência, como fez o Zhang et al. 2026 (TSE).
4. Usar dados de empresas ou incidentes reais, além de repositórios abertos.
5. Replicar as taxonomias além do Gang of Eight.
