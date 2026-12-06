# Revisão do mapeamento, rodada 2

O mapeamento foi feito pelo avaliador humano. Nas rodadas de revisão, o modelo de linguagem, como segundo avaliador, apontou divergências e alternativas, e o avaliador humano decidiu cada item.

## Decisões aplicadas em 20/11/2026

| Item | Decisão | Quem decidiu |
| --- | --- | --- |
| A1 | A1-b: Idempotency mantém o nome e ganha definição ampliada | Avaliador humano |
| A2 a A11 | Aprovados | Avaliador humano |
| D1 | D1-a: Configuration Data por domínio | Avaliador humano |
| A12 | A12-a: Logging fica como categoria específica | Mantida a decisão da rodada 1 |
| P2 | P2-a: manter as categorias aprovadas e explicar no artigo | Aprovado ao fechar a revisão |
| D2 | D2-a: Service com Resource Allocation, Health Probes, Scheduling and Scaling e Panic | Aprovado ao fechar a revisão |
| D3.1 | D3.1-a: Security & SCA do Ribeiro cai nas três subcategorias | Aprovado ao fechar a revisão |
| D3.2 | D3.2-a: race condition do Hassan 2024 vai para Resilience and Error Handling | Aprovado ao fechar a revisão |
| D3.3 | D3.3-a: Credential fica em Configuration Data, como no Gang of Eight | Aprovado ao fechar a revisão |
| B1 a B11 | Coluna D1-a | Aprovado ao fechar a revisão |
| C1 a C4 | Ficam fora do mapeamento | Aprovado ao fechar a revisão |

Os itens marcados "Aprovado ao fechar a revisão" seguiram a opção padrão, aprovada pelo avaliador humano ao fechar a revisão. Qualquer um pode ser trocado depois, com nova execução de `sintese.py`.

O texto abaixo é o registro das opções apresentadas.

## Já decidido na rodada 1

- Aprovadas como categorias novas: Tool and API Misuse (A2), Compatibility and Versioning (A3), Referencing (A4), Templating (A5), System Interaction (A6), Resilience and Error Handling (A7) e Intent Misalignment (A8).
- Aprovadas como específicas: Input Handling (A9), Auxiliary (A10), Performance (A11) e Logging (A12). O A12 volta abaixo, porque o avaliador humano comentou sobre Logging e Documentation.
- Aplicação da regra 5: toda categoria com subcategorias precisa ter subcategorias que cubram tudo. Um defeito de Configuration Data, por exemplo, precisa cair em pelo menos uma subcategoria. Uma categoria de origem pode cair em mais de uma subcategoria.

---

## Parte 1. Pendências do bloco A

### A1. Ampliar Idempotency para cobrir a reconciliação de estado

**O que a literatura diz:**

| Fonte | O que sustenta |
| --- | --- |
| El Hayani et al. 2027 (JSS), a revisão de 123 estudos | Tem uma subcategoria chamada **"Idempotency & State Management"**, que junta não idempotência, problemas de gestão de estado, configuration drift e sobrescrita incondicional. É o apoio mais direto à proposta do avaliador humano |
| El Hayani et al. 2027 | Define problemas operacionais como "violações de idempotência, erros de ordem de dependência, falhas de gestão de estado" no mesmo grupo |
| Hanappi, Hummer e Dustdar 2016 (OOPSLA, DOI 10.1145/2983990.2984000) | Testam **convergência** e idempotência juntas em scripts Puppet. Convergência é chegar ao estado desejado, que é o objetivo da reconciliação |
| Couch e Sun 2003 (DSOM, LNCS, DOI 10.1007/978-3-540-39671-0_4) | O Drosos usa esse trabalho para definir idempotência. O título trata da estrutura algébrica da convergência |
| Hummer et al. 2013 (Middleware, DOI 10.1007/978-3-642-45065-5_19) | Testes de idempotência para IaC |

**O que pesa contra:** o Hassan 2024 e o Drosos 2024 têm, cada um, uma categoria de idempotência separada das categorias de estado na mesma taxonomia. Com idempotência virando subcategoria, essa separação continua visível.

**Leitura:** os três trabalhos clássicos (Hanappi, Hummer e Dustdar, 2016; Couch e Sun, 2003; Hummer et al., 2013) foram lidos, ao lado das descrições de El Hayani e de Drosos.

**Proposta:**

- Nome: **"Idempotency and State Reconciliation"**, seguindo o "Idempotency & State Management" do El Hayani.
- Definição: o artefato não leva o sistema ao estado desejado de forma estável, seja porque execuções repetidas mudam o sistema, seja porque o estado atual é lido, comparado ou reconciliado de forma errada.
- Subcategorias:
  - Non-idempotence, que é a Idempotency original do Gang of Eight.
  - State Inference.
  - Reconciliation Logic.
  - Inventory.

**Opções:** A1-a, a proposta acima. A1-b, manter o nome "Idempotency" com a definição ampliada e as mesmas subcategorias.

**Decisão:** A1-b. O nome "Idempotency" do Gang of Eight fica, para não confundir a taxonomia com a do El Hayani. O El Hayani entra como citação que sustenta a ampliação.

### A12. Logging vai para Documentation?

Foram conferidas as palavras-chave que classificam um commit como Documentation:

| Estudo | Palavras-chave de Documentation |
| --- | --- |
| Gang of Eight (Tabela 3) | doc, comment, spec, licens, copyright, noti, readm |
| Replicação de Oliveira et al., ESEM 2025 (Tabela II) | doc, comment, licens, copyright, notic, readm, descript |

Nenhuma das duas listas tem "log". Na replicação de Oliveira et al., um commit sobre logging só cai em Documentation se mexer em comentário. Pela definição dos dois estudos, Documentation trata de informação errada em comentário, nota ou README. O Logging do Hassan 2022 trata de log demais, de menos ou duplicado na execução do teste.

**Opções:** A12-a, Logging fica como categoria específica (opção aprovada pelo avaliador humano). A12-b, Logging vai para Documentation mesmo sem apoio nas palavras-chave, com a justificativa no texto.

**Decisão:**

---

## Parte 2. O que a replicação de Oliveira et al. diz sobre decisões já aprovadas

Na Tabela II da replicação de Oliveira et al. (ESEM 2025), a função de Dependency procura estas palavras: requir, depend, relation, order, sync, **compatibil**, ensure, inherit, **version**, **deprecat**, packag, **path**, **modul**, **upgrad**, updat. O Gang of Eight original já tinha "compat" em Dependency.

O texto do ESEM também registra duas decisões dos avaliadores: erros de tipo foram juntados a **Syntax**, e erros de concorrência foram juntados a **Configuration Data**.

Isso significa que, na replicação de Oliveira et al.:

| Item aprovado | O que a replicação faz |
| --- | --- |
| A3 Compatibility and Versioning | Versão, compatibilidade, depreciação e upgrade são Dependency |
| A4 Referencing (Path do Hassan 2026) | Path é Dependency |
| A2 Tool and API Misuse (Module do Hassan 2026) | Módulo é Dependency |
| C06 Type, hoje em Configuration Data | Erro de tipo é Syntax |
| A7 Race Condition do Mutiny | Concorrência é Configuration Data |

As palavras-chave do ACID são uma regra automática de busca, e não a definição da categoria. Mesmo assim, um avaliador pode apontar a diferença. Há dois caminhos:

- **P2-a.** Manter o que foi aprovado e explicar no artigo que a taxonomia unificada separa o que o ACID junta por palavra-chave. A separação é sustentada pelas taxonomias que distinguem os dois: o Zhang TSE e o Drosos têm dependência e compatibilidade como categorias diferentes.
- **P2-b.** Seguir a replicação de Oliveira et al.: Compatibility vira a subcategoria "Versioning" de Dependency, Type vai para Syntax e Race Condition vai para Configuration Data. Referencing e Tool and API Misuse continuam, porque o Path e o Module são só uma parte delas.

**Decisão:**

---

## Parte 3. Subcategorias que cubram tudo

### D1. Configuration Data: por domínio ou por tipo de erro?

As taxonomias dividem configuração por dois critérios diferentes:

- **Por domínio** (o que está sendo configurado):
  - Gang of Eight: storage, file system, network, credential e cache.
  - Replicação de Oliveira et al.: as mesmas cinco, com definições mais amplas.
  - Hassan 2022: network, operating system, software e storage.
- **Por tipo de erro** (o que está errado no valor):
  - Nasiri: valor ilegal, formato ilegal e parâmetro ausente.
  - Zhang FSE: valor ausente e valor padrão inventado.
  - Nekrasov: argumento não permitido e argumento ausente.
  - Hassan 2026: atributo e parâmetro.

As categorias de tipo de erro não dizem o domínio, e as de domínio não dizem o tipo de erro. Uma lista única de subcategorias precisa escolher um dos critérios.

**D1-a. Por domínio, partindo do Gang of Eight.**

| Subcategoria | O que entra |
| --- | --- |
| Storage | Gang of Eight, ESEM, Hassan 2022 (storage), Zhang TSE Volume Mounting |
| File System | Gang of Eight, ESEM |
| Network | Gang of Eight, ESEM, Hassan 2022 (network) |
| Credential | Gang of Eight, ESEM |
| Cache | Gang of Eight, ESEM |
| Operating System and Software | Hassan 2022 (OS e software) |
| Resource Arguments (nova) | Argumentos do próprio recurso de IaC, definidos pelo schema do provider ou do módulo: Nasiri (4 categorias), Hassan 2026 Attribute & Parameter, Nekrasov Schema, Zhang FSE (Missing Value, Self-defined Property e Arbitrary Default Value), Zhang TSE Property Annotation e Data Fields |

- A favor: preserva as subcategorias do Gang of Eight e da replicação de Oliveira et al., e o achado "network é a subcategoria mais frequente" continua visível.
- Contra: "Resource Arguments" junta 11 categorias de origem.

**D1-b. Por tipo de erro.**

| Subcategoria | O que entra |
| --- | --- |
| Missing or Extra Setting | Nasiri Illegal Existence, Zhang FSE Missing Value, parte do Nekrasov Schema |
| Invalid Value | Nasiri Illegal Value e Legal Value, Hassan 2026 Attribute & Parameter, Zhang FSE Arbitrary Default Value, Zhang TSE Property Annotation e Volume Mounting |
| Wrong Type or Format | Nasiri Illegal Format, Zhang TSE Data Fields |
| Hard-coded Value | Drosos Hardcoded Values |

- O domínio (network, storage e outros) passa a ser um atributo registrado na extração.
- A favor: todas as categorias de origem cabem sem uma subcategoria grande demais.
- Contra: as subcategorias do Gang of Eight e da replicação de Oliveira et al. deixam de ser subcategorias.

**Decisão:**

### D2. Service

Hoje Service tem Resource Allocation, Health Probes e Scheduling and Scaling. A replicação de Oliveira et al. dividiu Service em:

- **Resource:** recurso de infraestrutura mal configurado ou mal posicionado.
- **Panic:** falha inesperada em tempo de execução num sistema bem configurado, por exemplo reboot ou health check falhando depois de uma mudança do provedor.

Sem Panic, o Panic do ESEM fica sem lugar.

- **D2-a.** Manter as três atuais e acrescentar Panic como quarta subcategoria.
- **D2-b.** Usar as duas do ESEM. Resource absorve Resource Allocation e Scheduling and Scaling. Health Probes vai para Panic, porque os dois tratam de health check.
- **D2-c.** Usar Resource, Health Probes e Scheduling and Scaling, e tratar o Panic do ESEM como efeito, fora do mapeamento, porque descreve uma falha num sistema bem configurado.

**Decisão:**

### D3. Security: categorias que não cabem nas três subcategorias

As subcategorias atuais são Access Control and Privileges, Secrets and Sensitive Data e Insecure Communication. Três casos não cabem direito:

| Caso | O que é | Opções |
| --- | --- | --- |
| D3.1 Ribeiro: Security & SCA Compliance (49 commits) | Commits que corrigem ou silenciam alertas do Checkov, sem dizer qual é o problema | **a)** Cair nas três subcategorias. **b)** Subcategoria nova "Policy Compliance". **c)** Sair do mapeamento, porque descreve a reação a uma ferramenta |
| D3.2 Hassan 2024: Security, subcategoria race condition (38 de 476) | Condição de corrida tratada como segurança no estudo | **a)** Ir para Resilience and Error Handling, junto com o Race Condition do Mutiny. **b)** Ficar em Security, com uma subcategoria nova "Concurrency" |
| D3.3 Credential (Gang of Eight) e Secrets | O Gang of Eight põe credencial de usuário em Configuration Data e segredo fixo no código em Security | **a)** Manter assim, como no original. **b)** Juntar tudo em Security / Secrets |

O D3.3 só faz sentido se o avaliador humano escolher D1-a.

**Decisão D3.1:**

**Decisão D3.2:**

**Decisão D3.3:**

---

## Parte 4. Bloco B reformulado

As escolhas abaixo dependem do D1. Para cada uma, indico o destino em D1-a e em D1-b.

| # | Categoria de origem | O que é | Destino em D1-a | Destino em D1-b | Alternativa |
| --- | --- | --- | --- | --- | --- |
| B1 | Rahman 2023: Absent Resource Limit (80 de 1.051) | Contêiner sem limite de CPU e memória; o estudo trata como segurança (risco de esgotar o nó) | Service / Resource | Service / Resource | Security / Access Control |
| B2 | Ghorab 2026: Filesystem Configuration (15.4%) | readOnlyRootFilesystem desligado, montagem e persistência de volume | Security / Access Control | Security / Access Control | Configuration Data / File System (só em D1-a) |
| B3 | Mendis 2024: Environment Inference | Role, módulo, host, arquivo ou variável que não foram encontrados | Dependency / Missing or Wrong Artifact | Igual | Referencing |
| B4 | Mutiny: Human Mistake (33 de 81) | Comando ou configuração errada; 10 dos 33 são dimensionamento de recurso | Configuration Data / Resource Arguments e Service / Resource | Configuration Data / Invalid Value e Service / Resource | Só a subcategoria de Configuration Data, sem Service |
| B5 | Zhang TSE: Data Fields (87 de 719) | Sintaxe (35), restrição violada (30), tipo (19), base64 (2), URL (1) | Configuration Data / Resource Arguments e Syntax | Configuration Data / Wrong Type or Format e Syntax | Só a subcategoria de Configuration Data, sem Syntax |
| B6 | Zhang TSE: Container Provisioning (52 de 719) | Argumentos de linha de comando (43) e recursos do contêiner (9) | Configuration Data / Operating System and Software e Service / Resource | Configuration Data / Invalid Value e Service / Resource | Só Service / Resource |
| B7 | Zhang TSE: Orphanism (10 de 719) | Recurso não desalocado; 7 afetam desempenho | Service / Resource | Igual | Categoria específica "Resource Lifecycle" |
| B8 | Nekrasov 2026: Schema | Argumento não permitido (326), ausente (140), bloco ou recurso não suportado | Configuration Data / Resource Arguments | Configuration Data / Missing or Extra Setting e Invalid Value | Também Tool and API Misuse, pelos recursos não suportados |
| B9 | Hassan 2026: Logic & Compliance | Lógica errada ou requisito não cumprido no playbook gerado | Intent Misalignment | Igual | Conditional |
| B10 | Ribeiro 2026: Dependency & Version Management (231 commits) | Restrição de versão de provider e módulo | Compatibility and Versioning (P2-a) ou Dependency / Versioning (P2-b) | Igual | Nenhuma |
| B11 | Drosos 2024: Hardcoded Values | Valor fixo no código; o Gang of Eight juntou hard-coded values a Configuration Data | Configuration Data / Resource Arguments | Configuration Data / Hard-coded Value | Security / Secrets, se forem segredos |

Nos itens com dois destinos, a categoria de origem cai nos dois. A regra 6 permite isso.

**Decisão B1 a B11** (escreva "ok" para aceitar a coluna da opção D1 escolhida, ou o número e a alternativa):

---

## Parte 5. Bloco C

A regra das subcategorias não afeta este bloco, porque estas categorias ficam fora do mapeamento. Só confirme se continuam fora.

| # | Categoria | O que é | Por que fica fora |
| --- | --- | --- | --- |
| C1 | Mutiny: Bug, Low-Level Issues e Failing Application | Bug em qualquer código, hardware e aplicação com eventos demais | Genérica ou fora de IaC |
| C2 | Ribeiro: General Maintenance (5.052 commits, 74.86%) | Verbos gerais como add, update e fix | Não diz qual é o defeito |
| C3 | Nekrasov: Runtime | Erro na fase de execução da validação | Diz quando o erro aparece, sem dizer o tipo |
| C4 | BugsInKube: Special Interest Group | Componente do Kubernetes responsável | Classifica por componente |

Se o avaliador humano escolher D3.1-c, o Security & SCA do Ribeiro entra aqui como C5.

**Decisão C1 a C4:**

---

## Rodada 3. Decisões reabertas pela revisão independente do C02 (20/11/2026)

A extração do C02 foi conferida uma segunda vez contra o PDF, junto com o tratamento dado ao C01. As correções factuais já foram aplicadas (definições do artigo, amostra, concordância, validação, ameaças e nomes originais Cloud, Configuration e Logic). O Panic, que tinha sido atribuído ao C01 sem apoio no texto, foi retirado. Ficam quatro decisões.

| # | Questão | Recomendação |
| --- | --- | --- |
| R1 | Panic tem agora apoio de um estudo só (C02), e a regra 5 pede dois para dividir uma categoria do Gang of Eight. Os exemplos de Panic no artigo são health checks falhando (EC2, grace period de Auto Scaling Group) | D2-c: tirar a subcategoria Panic. O Service do C02 vai para Resource Allocation e Health Probes, com correspondência "Parcial" |
| R2 | O C02 usa as categorias do Gang of Eight por desenho, e os autores conheciam o original. Hoje ele conta como estudo independente nas contagens (Documentation, por exemplo, fica "Compartilhada" só por causa dele) | Contar o Gang of Eight e a replicação como uma linhagem: uma fonte só nas contagens de estudos, e os dois fora da regra 6 |
| R3 | O C02 juntou erros de concorrência em Configuration Data. A race condition dos outros estudos foi para Resilience and Error Handling | Trocar a correspondência de Configuration Data do C02 para "Parcial", com nota |
| R4 | O artigo do C02 aceita arquivos .tf além de CDKTF. Na matriz, o C02 conta só como PL-IaC | Pergunta ao autor: o corpus do C02 inclui Terraform HCL puro? |

**Decisões (20/11/2026):**

- R1: manter Panic. O segundo apoio vem do KubeChecker (Sun et al. 2025), que estuda defeitos latentes que só aparecem em tempo de execução; a Elasticity dele vai para Scheduling and Scaling e Panic.
- R2: aceita. Gang of Eight e replicação contam como uma linhagem (coluna "fontes" em `taxonomia-unificada.csv`). Documentation virou específica.
- R3: aceita. Configuration Data do C02 passa a "Parcial", porque inclui erros de concorrência que a síntese põe em Resilience and Error Handling.
- R4: sim, o corpus do C02 inclui Terraform HCL. O C02 conta como PL-IaC e Terraform na matriz.
