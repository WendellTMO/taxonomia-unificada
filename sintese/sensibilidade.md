# Análises de sensibilidade

Gerado por `sensibilidade.py`.

## 1. Categorias acomodadas no Gang of Eight, por tipo de correspondência

78 de 113 (69%) categorias de origem foram acomodadas nas oito categorias.

| Correspondência | Categorias | Parte das acomodadas |
| --- | --- | --- |
| Equivalente | 25 | 32% |
| Mais restrita | 28 | 36% |
| Mais ampla | 1 | 1% |
| Parcial | 21 | 27% |
| Nova (subcategoria criada na ampliação de Idempotency) | 3 | 4% |

## 2. Idempotency ampliada contra Idempotency e State Reconciliation separadas

| Versão | Acomodadas no Gang of Eight | Categoria | Fontes | Níveis |
| --- | --- | --- | --- | --- |
| Ampliada | 78 de 113 (69%) | Idempotency | 8 | 6 |
| Separada | 67 de 113 (59%) | Idempotency | 3 | 3 |
| Separada | | State Reconciliation | 6 | 4 |

## 3. QP3: consequências no primeiro destino contra nos dois destinos

Só Data Fields (Configuration Data e Syntax) e Container Provisioning (Configuration Data e Service) têm dois destinos. Cada defeito tem uma única consequência no estudo original, e o total é 719.

| Categoria | Modo | Defeitos | Outage | Crash | Operação incorreta |
| --- | --- | --- | --- | --- | --- |
| Service | primeiro | 44 | 36% | 11% | 11% |
| Service | ambos | 96 | 42% | 9% | 14% |
| Configuration Data | primeiro | 181 | 30% | 38% | 13% |
| Configuration Data | ambos | 181 | 30% | 38% | 13% |
| Syntax | ambos | 87 | 17% | 66% | 7% |
| Dependency | primeiro | 105 | 28% | 6% | 44% |
| Dependency | ambos | 105 | 28% | 6% | 44% |
| Security | primeiro | 92 | 13% | 2% | 68% |
| Security | ambos | 92 | 13% | 2% | 68% |

## 4. Recorrência por fonte e por grupo de pesquisa

| Categoria | Fontes | Grupos de pesquisa |
| --- | --- | --- |
| Security | 11 | 7 |
| Configuration Data | 10 | 5 |
| Idempotency | 8 | 5 |
| Syntax | 8 | 5 |
| Service | 7 | 5 |
| Dependency | 6 | 3 |
| Tool and API Misuse | 6 | 4 |
| Compatibility and Versioning | 5 | 4 |
| Resilience and Error Handling | 4 | 4 |
| Conditional | 3 | 1 |
| Input Handling | 3 | 3 |
| Intent Misalignment | 2 | 2 |
| Referencing | 2 | 1 |
| System Interaction | 2 | 2 |
| Templating | 2 | 2 |
| Auxiliary | 1 | 1 |
| Documentation | 1 | 1 |
| Logging | 1 | 1 |
| Performance | 1 | 1 |

## 5. Categorias mais recorrentes em subconjuntos do corpus

| Subconjunto | Estudos | Seis categorias com mais fontes |
| --- | --- | --- |
| Corpus completo | 20 | Security (11); Configuration Data (10); Idempotency (8); Syntax (8); Service (7); Dependency (6) |
| Sem estudos de Kubernetes | 11 | Configuration Data (8); Syntax (7); Dependency (5); Idempotency (5); Security (4); Tool and API Misuse (4) |
| Sem os sete estudos com A. Rahman entre os autores | 13 | Security (7); Configuration Data (6); Idempotency (5); Service (5); Syntax (5); Compatibility and Versioning (3) |
| Sem a linhagem do Gang of Eight | 18 | Security (10); Configuration Data (9); Idempotency (7); Syntax (7); Service (6); Tool and API Misuse (6) |
| Sem Nasiri et al. (2025) | 19 | Security (11); Configuration Data (9); Idempotency (8); Syntax (8); Service (7); Compatibility and Versioning (5) |
| Sem os dois estudos baseados em documentação | 18 | Security (10); Configuration Data (9); Idempotency (8); Syntax (8); Service (6); Compatibility and Versioning (5) |
| Pontuação de qualidade 3 ou mais | 14 | Security (9); Configuration Data (8); Syntax (7); Idempotency (6); Compatibility and Versioning (4); Dependency (4) |
