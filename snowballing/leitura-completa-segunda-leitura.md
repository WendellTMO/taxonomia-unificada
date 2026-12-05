# Leitura completa dos candidatos da segunda leitura

A segunda leitura da triagem (Scopus e snowballing) apontou 4 registros que a pré-triagem tinha excluído. Leitura completa em 20/11/2026, com apoio de LLM (Claude). PDFs em `artigos/09-candidatos-segunda-leitura/`.

| OpenAlex | Estudo | Decisão | Motivo |
| --- | --- | --- | --- |
| W7125925649 | Bo et al. 2025, ASE | Incluir | Classifica as causas raiz de 125 vulnerabilidades reais em controllers do ecossistema Kubernetes |
| W4368408077 | Goodwin, Quinn e Kuper 2023, SESAME | Incluir com ressalva | Classifica 103 bugs reais do Knative Serving, que roda como controllers sobre o Kubernetes; as categorias misturam critérios |
| W4388483122 | Static Analysis Alerts for Terraform, SecDev 2023 | Excluir | Classifica alertas do Checkov, sem confirmar que são defeitos (mesma regra que excluiu o S147) |
| W7202345681 | Agyekum e Santos 2026, ESEM | Excluir | Classifica a mudança de código que fez um alerta do Checkov reaparecer depois de um reparo por LLM; não classifica o defeito |

Com os dois incluídos, o corpus passa de 18 para 20 estudos.

## W7125925649. Understanding Resource Injection Vulnerabilities in Kubernetes Ecosystems

- Referência: Bo, Lu, Li, Chen, Wang, Yu, Li e Huo. ASE 2025. DOI 10.1109/ASE63991.2025.00220. 13 páginas.
- Nível e tecnologia: controllers de 519 projetos CNCF que reconciliam recursos do Kubernetes; nível orquestrador.
- Dados: 8.306 vulnerabilidades de bases públicas, filtradas por palavra-chave, depois por LLM (DeepSeek-R1) e por fim manualmente, até 125.
- Codificação: três pesquisadores classificaram todas as vulnerabilidades de forma independente e revisaram as classificações uns dos outros; um quarto especialista mediou os desacordos. Sem kappa.
- Causas raiz: Missing Validation (108, 86.4%) e Wrong Validation (17, 13.6%). As subcausas de Missing Validation são mudança de fronteira de confiança (47.2%), conteúdo malicioso de fontes externas (23.2%) e confusão de responsabilidade de validação (16.0%).
- Mapeamento: as duas causas vão para Input Handling (o controller trata mal um campo de entrada) e para Security / Access Control and Privileges (a consequência é escalada de privilégio).
- Ressalva: só segurança, mas com classificação de causa raiz, pela mesma regra que manteve o Rahman et al. 2023.

## W4368408077. What goes wrong in serverless runtimes? A survey of bugs in Knative Serving

- Referência: Goodwin, Quinn e Kuper. SESAME 2023 (workshop do EuroSys). DOI 10.1145/3592533.3592806. 7 páginas.
- Nível e tecnologia: Knative Serving, plataforma serverless feita de controllers sobre o Kubernetes; nível orquestrador, como os operators do Xu et al. 2024.
- Dados: 103 bugs do issue tracker do Knative Serving, de janeiro de 2020 a fevereiro de 2023.
- Codificação: não descrita em detalhe; sem número de avaliadores nem concordância.
- Categorias (sobrepostas) e mapeamento:

| Categoria | Bugs | Destino |
| --- | --- | --- |
| Status Conditions | 40 | Idempotency / State Inference |
| Kubernetes Interactions | 32 | Idempotency / Reconciliation Logic |
| Configuration | 28 | Input Handling (a plataforma trata mal os parâmetros; os autores excluem misconfiguration do usuário) |
| Autoscaling | 27 | Service / Scheduling and Scaling |
| Request Routing | 18 | Service / Resource Allocation |
| Version Semantics | 7 | Idempotency / Reconciliation Logic |
| Invocation History | 5 | Resilience and Error Handling |

- Ressalva: as categorias misturam princípio violado, componente e causa raiz.

## Excluídos

- **Characterizing Static Analysis Alerts for Terraform Manifests (SecDev 2023, DOI 10.1109/SecDev56634.2023.00014).** As 10 categorias vêm de mensagens de alerta do Checkov em 11 repositórios. Um alerta é uma regra da ferramenta violada, sem confirmação de que há defeito. Sai pela mesma regra do S147 ("tipos vêm das ferramentas").
- **Does Fixing Break Security? (ESEM 2026, DOI 10.4230/LIPIcs.ESEM.2026.50).** As categorias (resource restructuring 79.0%, configuration drift 15.5% e argument removal 3.6%) descrevem a mudança no código que fez uma verificação do Checkov voltar a falhar. Elas não classificam o defeito, e a medida é o alerta da ferramenta.
