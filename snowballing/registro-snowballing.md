# Registro do snowballing

- Data: 20/11/2026
- Fonte: OpenAlex (api.openalex.org). A proposta previa o Google Scholar para o forward. A troca aconteceu porque o Scholar bloqueia consulta automática, e o OpenAlex é aberto e reproduzível.
- Sementes: os 15 estudos de `extracao/extracao-estudos.csv` (11 do corpus inicial e 4 do Scopus).
- Rodadas: uma de backward e uma de forward, como na proposta.
- Scripts: `snowballing_openalex.py` (coleta) e `triagem_snowballing.py` (pré-triagem).
- Respostas brutas do OpenAlex: `brutos/<semente>.json`.

## Números

| Etapa | Registros |
| --- | --- |
| Backward (referências das 15 sementes) | 613 |
| Forward (trabalhos que citam as sementes) | 442 |
| Candidatos únicos depois de juntar as duas direções | 795 |
| Já no corpus | 14 |
| Já triados no Scopus | 17 |
| Excluídos por existirem só no arXiv | 59 |
| Excluídos por não citarem IaC no título nem no resumo | 387 |
| Excluídos pelo título e resumo, regra geral (IaC sem classificação de defeitos) | 293 |
| Excluídos pelo título e resumo, com motivo próprio | 20 |
| Revisão relacionada (fundamentação) | 1 |
| Para leitura completa | 4 |

Os números de backward e forward somam ocorrências por semente. Um mesmo trabalho pode aparecer para várias sementes.

## Candidatos para leitura completa

| OpenAlex | Estudo | Por que entra |
| --- | --- | --- |
| W4402442668 | An Empirical Study on Kubernetes Operator Bugs (ISSTA 2024) | 210 bugs de 36 operators, com causa, manifestação, impacto e correção |
| W4415035879 | Large Language Models for IT Automation Tasks: Are We There Yet? (ACL Findings 2026) | Classifica 1.517 falhas (este registro anotava 1.411; o texto publicado traz 1.517) de execução de Ansible gerado por LLM |
| W4412129645 | KubeChecker: Detecting Configuration Bugs in Container Orchestration (DSN-S 2025) | Padrões de defeito de configuração comparados com tickets reais da Huawei Cloud; conferir páginas |
| W4390412078 | An Empirical Study of Task Infections in Ansible Scripts (EMSE 2023) | Sem resumo no OpenAlex; conferir se é só segurança |

## Segunda leitura (20/11/2026)

A segunda leitura revisou de novo os 795 candidatos do snowballing e os 150 do Scopus, procurando falsos negativos. Ela apontou 4 registros, todos lidos por inteiro (`leitura-completa-segunda-leitura.md`): 2 entraram (Bo et al. 2025 e Goodwin et al. 2023) e 2 saíram. Ela também mostrou que a pré-triagem tinha excluído como "só segurança" estudos que classificam defeitos de segurança, o que contradiz a regra aplicada ao Rahman et al. 2023.

## Excluídos que merecem registro

- "Bugs in Infrastructure as Code" (Rahman et al., 2018) existe só no arXiv. É o estudo de categorias de defeitos com ODC citado no S016. Sai pela regra do arXiv.
- "The Ultimate Configuration Management Tool? Lessons from a Mixed Methods Study of Ansible's Challenges" (2025) aparece só no arXiv. Não conferi se já tem versão publicada.
- "An Empirical Study and Benchmark of Kubernetes Misconfiguration Scanners" (FSE 2026) sai da disciplina, mas serve para a QP de ferramentas do ESEM.

## Conferência dos excluídos por arXiv

Feita em 20/11/2026 para saber se algum dos 59 tinha versão revisada por pares que o OpenAlex não ligou ao registro do arXiv.

- Dos 59, 33 não tratam de IaC e sairiam pelo tema de qualquer forma.
- Os 26 que tratam de IaC foram buscados um a um no Crossref pelo título. Só um tem versão fora do arXiv: "Terraform: Automating Infrastructure as a Service", publicado no International Journal of Science and Research (2024). É um texto descritivo sobre Terraform, sem classificação de defeitos, e continua fora.
- Para "Bugs in Infrastructure as Code" (Rahman et al., 2018), também busquei pelo autor e por termos do resumo, porque o título pode ter mudado na publicação. Nenhuma das publicações do autor no Crossref é a mesma categorização com ODC.
- A busca automática dos 59 no OpenAlex e no Crossref (`verificar_arxiv.py`, `arxiv-verificacao.csv`) teve 9 consultas bloqueadas por limite de uso. A cota diária gratuita do OpenAlex para o IP acabou e só volta à meia-noite UTC. Os 26 de IaC foram refeitos só no Crossref, sem falhas.
- Limite: a busca pelo título não acha uma versão publicada que tenha mudado de nome.

## Limitações

- O OpenAlex não encontra todas as referências de cada artigo. Para o Oliveira et al. 2025, ele achou 18 de 21 referências cadastradas; a lista real do artigo pode ser maior.
- A regra 4 (sem termo de IaC) foi automática. Ela pode ter tirado algum estudo que use só termos como "configuration" ou "deployment".
- A coluna `sugestao` traz a avaliação do modelo de linguagem (Claude), que atuou como segundo avaliador. A decisão final é do avaliador humano.
