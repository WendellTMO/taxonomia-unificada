# Comparação com as categorias de El Hayani et al. (2027)

Base: as 9 categorias e as subcategorias do pacote de replicação deles (`data/raw_data/classifications.md`, Zenodo v3.0, cópia em `artigos/05-revisoes-relacionadas/2027-elhayani-pacote-replicacao-v3.0.zip`) e as 19 categorias da nossa taxonomia (`taxonomia-unificada-v1.md`).

## Correspondência

| Nossa categoria | Categoria do El Hayani (subcategoria) | Relação |
| --- | --- | --- |
| Conditional | Control Flow & Logic (Program Flow: conditional execution logic) | Converge |
| Configuration Data | Data & Variable Management (Configuration Data); Domain-specific (networking e storage configurations); Syntactic & Linguistic (invalid property value) | Eles espalham em três categorias |
| Dependency | Operational (Dependencies & Integration) | Converge |
| Documentation | Maintainability & Documentation (Code Readability: poor documentation) | Converge |
| Idempotency (ampliada) | Operational (Idempotency & State Management) | Converge |
| Security | Security; Domain-specific (pod security contexts) | Converge, com uma parte na categoria de domínio |
| Service | Performance & Resource Management (missing resource limits, lack of auto-scaling); Domain-specific (probes and health checks, load balancer) | Eles espalham em duas categorias |
| Syntax | Syntactic & Linguistic (Syntax & Formatting) | Converge |
| Tool and API Misuse | Syntactic & Linguistic (Language Constructs), em parte | Parcial |
| Compatibility and Versioning | Maintainability & Documentation (Version Control & Compatibility: compatibility problems, deprecation handling) | Diverge no enquadramento |
| Resilience and Error Handling | Operational (Error Handling & Reliability) | Converge |
| Referencing | Data & Variable Management (Variable Management: undefined variables), em parte | Parcial |
| Templating | Data & Variable Management (Template handling) | Converge |
| System Interaction | Operational (Dependencies & Integration: module execution failures), em parte | Parcial |
| Performance | Performance & Resource Management | Converge |
| Intent Misalignment | Nenhuma | Só nossa |
| Input Handling | Nenhuma | Só nossa |
| Auxiliary | Nenhuma | Só nossa |
| Logging | Nenhuma | Só nossa |

Categorias deles sem correspondente na nossa: Structural (abstração, modularidade, estrutura do código) e a parte de reuso de código de Maintainability & Documentation. As duas tratam de code smells, que ficaram fora do escopo da nossa revisão pelo critério de exclusão.

## Resumo

- 9 das nossas 19 categorias convergem com uma categoria deles.
- 6 têm correspondência parcial ou espalhada em mais de uma categoria deles.
- 4 não têm correspondente: Intent Misalignment, Input Handling, Auxiliary e Logging.

## Pontos para a discussão do artigo

1. **A ampliação de Idempotency tem respaldo independente.** Eles juntam idempotência e gestão de estado na mesma subcategoria, partindo de outro corpus e de outra pergunta de pesquisa.
2. **O defeito mais frequente fica espalhado na taxonomia deles.** Configuration Data, a categoria mais frequente em quase todos os estudos, aparece em três categorias deles (Data & Variable, Domain-specific e Syntactic). Na nossa, ela fica numa categoria só, com subcategorias por domínio.
3. **Eles guardam o que é de Kubernetes numa categoria própria.** Probes, security contexts e configuração de rede e armazenamento ficam em "Domain-specific". Na nossa taxonomia, esses defeitos entram nas categorias gerais (Service, Security e Configuration Data). Isso permite comparar Kubernetes com as outras tecnologias na matriz categoria × tecnologia.
4. **Compatibilidade muda de lado.** Eles tratam compatibilidade e depreciação como problema de manutenção. Nos estudos do nosso corpus (Zhang TSE, Drosos, Mendis), a incompatibilidade de versão causa crash e outage em execução. Por isso ela é uma categoria de defeito própria na nossa taxonomia.
5. **O nível de código gerado por LLM só aparece na nossa.** A busca deles terminou em julho de 2025, antes das taxonomias de erro de LLM do nosso corpus. Intent Misalignment não tem correspondente.

## Limite

A correspondência foi feita pelas definições das subcategorias deles. Eles não publicam qual categoria de cada estudo foi para qual subcategoria, então a comparação é entre os esquemas, sem conferir estudo por estudo.
