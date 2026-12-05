# Leitura completa dos candidatos do Scopus

Leitura feita em 20/11/2026 com apoio de LLM (Claude). Os PDFs estão em `artigos/07-candidatos-scopus/`. A decisão final é do pesquisador.

## Resumo

| ID | Estudo | Sugestão | Motivo |
| --- | --- | --- | --- |
| S009 | Barletta et al. 2024, DSN | Incluir | Classifica 81 falhas reais do Kubernetes em faltas, erros e falhas, com falhas ordenadas por gravidade |
| S085 | Ghorab, Abdellatif e Saied 2026, AIware | Incluir | Taxonomia de misconfigurations em Kubernetes com 5 categorias e 21 subcategorias, a partir de 2.613 posts |
| S134 | Mahathevan et al. 2024, APSEC | Incluir com ressalva | Classifica 311 bugs do Kubernetes por componente e gravidade; a classificação por tipo de defeito é fraca |
| S014 | Nasiri et al. 2025, CCIS | Incluir com ressalva | Taxonomia de misconfigurations em Ansible; só temos slides e resumo; os dados vêm de manuais |
| S022 | Ghorab e Saied 2025, CLOUD | Excluir (versão anterior do S085) | Mesmo grupo e mesmo conjunto inicial de 681 posts; o S085 é a versão mais completa |
| S016 | Rahman 2018, ICST | Excluir | Tem 2 páginas (simpósio de doutorado) |
| S115 | Begoug, Ouni e Khelifi 2025, IEEE TSC | Excluir | A taxonomia classifica motivos de atualização de dependências, sem classificação de defeitos |

## Consequências para os casos de fronteira do corpus inicial

- O critério de exclusão diz "só segurança, sem classificação de defeitos". O S085 e o Rahman et al. 2023 tratam de segurança e trazem uma classificação, então os dois ficam.
- O Mendis et al. 2024 tem exatamente 4 páginas. O critério exclui "menos de 4 páginas", então ele fica.
- O Zhang et al. 2023 (ICSA-C) tem 3 páginas e sai pelo critério de tamanho.
- Com essas decisões, o corpus fica com 11 estudos iniciais mais 4 do Scopus, total de 15.

## S009. Mutiny! How Does Kubernetes Fail, and What Can We Do about It?

- Referência: Barletta, Cinque, Di Martino, Kalbarczyk e Iyer. DSN 2024. DOI 10.1109/DSN58291.2024.00016. 14 páginas.
- Tipo: original.
- Tecnologia e nível: Kubernetes, nível orquestrador.
- Fonte dos dados: 81 incidentes reais publicados em blogs e fóruns de empresas, mais cerca de 9.000 injeções de falta no etcd.
- Método de codificação: análise qualitativa de dados de falha de campo (FFDA) numa cadeia falta, erro e falha. Não informa quantos avaliadores nem concordância.
- Categorias de falta: Wrong Autoscale Trigger, Race Condition, Unverifiable Certificate, Bug, Human Mistake, Unmanaged Upgrade, Overload, Low-Level Issues e Failing Application.
- Categorias de falha, da menos para a mais grave: Timing, Less Resources, More Resources, Service Network, Stall e Cluster Outage.
- Frequências: Human Mistake (misconfiguration) causou 33 das 81 falhas; 15 das 81 foram Cluster Outage; 19 envolveram erros de comunicação.
- Impacto (QP3): é o estudo mais forte do corpus para impacto, porque ordena as falhas por gravidade e liga cada falta à falha que ela causa.
- Pacote de replicação: sim (dados e código do Mutiny).
- Para a análise crítica: os incidentes vêm de relatos públicos, que tendem a mostrar só os casos mais graves. Os próprios autores dizem que por isso não fazem análise quantitativa.

## S085. Kubernetes Misconfigurations in the Wild: Taxonomy, Evolution, and Automated Repair with LLMs

- Referência: Ghorab, Abdellatif e Saied. AIware 2026. DOI 10.1145/3805760.3814908. 10 páginas.
- Tipo: extensão do S022.
- Tecnologia e nível: Kubernetes (manifestos e Helm), nível script.
- Fonte dos dados: 2.613 posts do Stack Overflow (2015 a 2024) para a taxonomia; 10.000 arquivos do GitHub e 664 arquivos de 73 charts Helm para gravidade e evolução.
- Método de codificação: BERTopic hierárquico, depois dois praticantes rotulam de forma independente e resolvem diferenças por consenso. Não relata kappa.
- Categorias e frequências: Access and Privileges (23,8%), Resource Management and Probes (21,5%), Encryption and Permission Management (20,3%), Image and Network Security (19,0%) e Filesystem Configuration (15,4%). São 21 subcategorias no total.
- Impacto (QP3): gravidade vem das ferramentas (Datree, Snyk e kube-score), normalizada em três níveis. Das 14.375 misconfigurations, 60,19% são baixa, 38,27% média e 1,54% alta.
- Pacote de replicação: não verificado.
- Para a análise crítica: a gravidade vem das regras das ferramentas, sem incidentes reais. A taxonomia mudou de 7 categorias (S022) para 5 (S085) dentro do mesmo grupo, em um ano.

## S134. BugsInKube: A Collection of Reconciliation Bugs

- Referência: Mahathevan, Sivaparan, Sivapalarajah, Rathnayake e Shariffdeen. APSEC 2024. DOI 10.1109/APSEC65559.2024.00057. 5 páginas.
- Tipo: original (conjunto de dados).
- Tecnologia e nível: Kubernetes (código do próprio orquestrador), nível orquestrador e reconciliação de estado.
- Fonte dos dados: issues do GitHub do Kubernetes, filtradas de 44.321 para 1.770 e revisadas à mão até 311 bugs confirmados.
- Método de codificação: manual, por Special Interest Group (componente) e gravidade. Não informa avaliadores nem concordância.
- Categorias: por componente (API Machinery e Scheduling somam mais de 35%) e por gravidade (Major, Minor e Critical). Define o tipo "reconciliation bug", com 52 dos 311 (16%).
- Impacto (QP3): só a gravidade atribuída nas issues; o exemplo do artigo mostra um bug de reconciliação que esgota recursos e derruba o cluster.
- Pacote de replicação: sim (github.com/EmInReLab/BugsInKube), com script que reproduz os 52 bugs de reconciliação.
- Ressalva: a classificação é por componente e quase não diz o tipo do defeito. Conversa com o Hassan et al. 2024 (reconciliação de estado).

## S014. Towards a Taxonomy of Infrastructure as Code Misconfigurations: An Ansible Study

- Referência: Nasiri, Kumara, Tamburri e van den Heuvel. SummerSOC 2024, publicado em CCIS (Springer) em 2025. DOI 10.1007/978-3-031-72578-4_5.
- Fonte usada: resumo do Scopus e os slides da apresentação (junho de 2024). O texto completo não foi obtido.
- Tipo: original.
- Tecnologia e nível: Ansible, nível script. Os slides dizem que a taxonomia se aplica também a Terraform, Pulumi e Puppet.
- Fonte dos dados: 100 manuais de módulos do Ansible, dos quais saiu um catálogo de 25 erros de configuração.
- Método de codificação: não descrito nos slides.
- Categorias, nível de parâmetro: Illegal Parameter (Illegal Format, Illegal Value e Illegal Existence) e Legal Parameter (Legal Value e Legal Existence), com subcategorias como Value Range, Dependency Violations, Insecure Values, Missing Mandatory Parameters e Dead Parameters.
- Categorias, nível de unidade de configuração: Module Misuse, Module Dependency Violation, Environment Inconsistency, OS Incompatibility, Missing Components e Incompatible Components.
- Frequências e impacto: não há. A taxonomia descreve o que pode dar errado segundo a documentação, sem contar ocorrências.
- Pacote de replicação: protótipo de ferramenta (MisConfLinter); disponibilidade não verificada.
- Ressalva 1: o critério de inclusão pede "dados reais". Manuais são documentos reais, mas não registram defeitos observados.
- Ressalva 2: a extração fica limitada aos slides. O artigo precisa dizer isso.
- Para a análise crítica: é o único estudo que constrói a taxonomia a partir da documentação. Os autores são do mesmo grupo do Nekrasov et al. 2026 (JADS, Tilburg).

## S022. Towards Secure Cloud-Native Computing: Unveiling Kubernetes Misconfigurations with LLMs

- Referência: Ghorab e Saied. IEEE CLOUD 2025. DOI 10.1109/CLOUD67622.2025.00019.
- Dados: 681 posts do Stack Overflow, dois participantes e consenso.
- Categorias: Container Security, Resource Management, Probe Configuration, Permissions and Access, Image Configuration, API Usage e Network and Cryptography Configuration.
- Por que sai: o S085 usa o mesmo conjunto de 681 posts como ponto de partida e amplia para 2.613. A proposta manda ficar com a versão mais completa. Vale citar o S022 ao apresentar o S085.

## S016. Anti-Patterns in Infrastructure as Code

- Referência: Rahman. ICST 2018 (simpósio de doutorado). DOI 10.1109/ICST.2018.00057. 2 páginas.
- Por que sai: tem menos de 4 páginas.
- Pista para o snowballing: o texto cita um estudo de categorias de defeitos com ODC em Mozilla, OpenStack e Wikimedia, então "em revisão na TSE". Vale procurar a versão publicada.

## S115. Understanding AWS Provider Dependency Updates in IaC

- Referência: Begoug, Ouni e Khelifi. IEEE TSC, v. 18, n. 6, 2025. DOI 10.1109/TSC.2025.3601051. 17 páginas.
- Por que sai: a taxonomia (RQ4) classifica 9 motivos para atualizar o provider da AWS em 390 commits. Bug Fixes é só um dos motivos (6,4%).
- Nota de método: dois autores codificaram com kappa de 0,69. É um bom exemplo de relato de concordância para citar na análise crítica.
