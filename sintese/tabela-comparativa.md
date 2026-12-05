# Tabela comparativa dos estudos

Uma linha por estudo do corpus final (20). Fonte: `extracao/extracao-estudos.csv`. Níveis normalizados como em `sintese.py`.

| ID | Estudo | Veículo | Tecnologia | Nível | Fonte dos dados | Amostra | Categorias | Avaliadores | Concordância | Pacote |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | Rahman et al. 2020 | ICSE | Puppet | Script | Commits OSS | 1.448 commits (taxonomia); 80.425 (frequência) | 8 | 2 | Kappa 0.80 | Sim |
| C02 | Oliveira et al. 2025 | ESEM | Pulumi, Terraform (HCL e CDKTF), AWS CDK | Script | Commits OSS e de duas empresas | 3.364 commits (taxonomia); 36.082 commits de IaC em 541 repositórios (frequência) | 8 | 2 | Kappa 0.78 | Sim |
| C03 | Zhang et al. 2026 | TSE | Kubernetes, Helm | Script | Commits e issues OSS | 719 defeitos | 15 | 2 | Kappa 0.67 | Sim |
| C04 | Drosos et al. 2024 | OOPSLA | Ansible, Puppet, Chef | Ecossistema | Issues de módulos | 360 bugs | 6 sintomas e 10 causas | 3 | Consenso | Sim |
| C05 | Ribeiro e Neves 2026 | REIC | Terraform | Script | Commits OSS | 6.749 commits | 6 grupos | Automático | Não se aplica | Não verificado |
| C06 | Hassan et al. 2024 | FSE | Ansible | Reconciliação de estado | Commits e issues do Ansible | 5.110 defeitos | 8 | 2 | Krippendorff 0.83 e 0.81 | Sim |
| C07 | Mendis et al. 2024 | SEA4DQ | Ansible | Script | Execução de playbooks | 2.952 playbooks | 4 | 1 | Não informada | Não verificado |
| C08 | Nekrasov et al. 2026 | TOSEM | Terraform | Código gerado por LLM | Saída de LLM | 820 falhas (GPT-4o) | 4 e 4 (duas dimensões) | 1 | Não informada | Sim |
| C09 | Zhang et al. 2026 | FSE | CloudFormation | Código gerado por LLM | Saída de LLM | 153 cenários, 6 LLMs | 5 tipos em 3 estágios | Não informado | Não informada | Sim |
| C10 | Rahman et al. 2023 | TOSEM | Kubernetes | Script | Manifestos OSS | 2.039 manifestos; 1.051 ocorrências | 11 | 2 | Krippendorff 0.45 e 1.0 após discussão | Não verificado |
| C11 | Hassan e Rahman 2022 | ICST | Ansible | Teste | Commits de scripts de teste | 147 commits com bug | 7 | 2 | Kappa 0.87 | Não verificado |
| S009 | Barletta et al. 2024 | DSN | Kubernetes | Orquestrador | Incidentes publicados | 81 incidentes | 9 faltas e 6 falhas | Não informado | Não informada | Sim |
| S014 | Nasiri et al. 2025 | CCIS | Ansible | Script | Documentação (manuais) | 100 manuais; 25 erros | 2 níveis | Não informado | Não informada | Não verificado |
| S085 | Ghorab et al. 2026 | AIware | Kubernetes, Helm | Script | Posts do Stack Overflow | 2.613 posts | 5 (21 subcategorias) | 2 | Consenso | Não verificado |
| S134 | Mahathevan et al. 2024 | APSEC | Kubernetes | Orquestrador | Issues do Kubernetes | 311 bugs | Componente, gravidade e 1 tipo | Não informado | Não informada | Sim |
| W4402442668 | Xu et al. 2024 | ISSTA | Kubernetes (operators) | Orquestrador | Issues de operators | 210 bugs | 4 causas e 5 impactos | Todos os autores | Consenso | Sim |
| W4415035879 | Hassan et al. 2026 | ACL Findings | Ansible | Código gerado por LLM | Saída de LLM | 1.517 falhas | 9 | Não informado | Não informada | Sim |
| W4412129645 | Sun et al. 2025 | DSN-S | Kubernetes | Script | Documentação e issues; tickets da Huawei | 23 padrões | 4 | 1 | Consenso | Não verificado |
| W7125925649 | Bo et al. 2025 | ASE | Kubernetes (controllers CNCF) | Orquestrador | Bases de vulnerabilidades e patches | 125 vulnerabilidades | 2 causas raiz | 3 (mais um especialista) | Consenso | Sim |
| W4368408077 | Goodwin, Quinn e Kuper 2023 | SESAME | Knative sobre Kubernetes | Orquestrador | Issues do Knative Serving | 103 bugs | 7 (sobrepostas) | Não informado | Não informada | Não verificado |

Observações:

- O Mendis et al. 2024 analisa a execução de playbooks e foi tratado como nível script na síntese.
- No Nekrasov et al. 2026, 820 é a soma das 774 falhas técnicas e 46 de intenção do GPT-4o sem injeção de conhecimento.
- "Não verificado" quer dizer que o pacote não foi procurado nesta revisão. O estudo pode ter um.
