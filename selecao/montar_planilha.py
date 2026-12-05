"""Monta a planilha de seleção a partir da exportação do Scopus.

Uso: python3 montar_planilha.py <exportacao-scopus.csv>
Gera planilha-selecao.csv nesta pasta.

A coluna "sugestao" é uma pré-triagem por título e resumo. As colunas de
decisão ficam vazias para o pesquisador preencher.
"""
import csv
import os
import sys

# DOIs dos 12 estudos do corpus inicial (proposta da disciplina).
CORPUS = {
    "10.1145/3377811.3380409",
    "10.1109/esem64174.2025.00073",
    "10.1109/tse.2026.3659785",
    "10.1145/3689799",
    "10.5753/reic.2026.8471",
    "10.1145/3660790",
    "10.1109/icsa-c57050.2023.00073",
    "10.1145/3663530.3665019",
    "10.1145/3817608",
    "10.1145/3797142",
    "10.1145/3579639",
    "10.1109/icst53961.2022.00031",
}

LEITURA = "Leitura completa"
REVISAO = "Excluir (revisão, usar na fundamentação)"
EXCLUIR = "Excluir"

# Início do título (em minúsculas) -> (sugestão, motivo), a partir do título e do resumo.
# Título que não aparece aqui recebe "Excluir: título fora do tema".
SUGESTOES = [
    # Propõem uma classificação de defeitos ou falhas em IaC ou no orquestrador.
    ("towards a taxonomy of infrastructure as code misconfigurations", LEITURA,
     "Taxonomia de 25 erros de configuração em Ansible; conferir se manuais contam como dados reais"),
    ("kubernetes misconfigurations in the wild", LEITURA,
     "Taxonomia de misconfigurations em Kubernetes a partir de 2.662 issues do Stack Overflow; foco em segurança"),
    ("understanding aws provider dependency updates", LEITURA,
     "Taxonomia em Terraform; conferir se classifica defeitos ou só motivos de atualização"),
    ("mutiny! how does kubernetes fail", LEITURA,
     "Classifica falhas reais do Kubernetes (nível orquestrador)"),
    ("bugsinkube", LEITURA,
     "Categoriza 311 bugs confirmados do Kubernetes (nível orquestrador e reconciliação)"),
    ("anti-patterns in infrastructure as code", LEITURA,
     "Categoriza defeitos em scripts de IaC; conferir número de páginas (simpósio de doutorado)"),
    ("towards secure cloud-native computing", LEITURA,
     "Propõe taxonomia de tipos de misconfiguration em Kubernetes; conferir a origem dos dados"),
    # Revisões sobre IaC.
    ("quality assurance in infrastructure as code", REVISAO, "Revisão da literatura sobre qualidade em IaC"),
    ("tools for detecting security issues in infrastructure-as-code", REVISAO, "Revisão sobre ferramentas de segurança em IaC"),
    ("static analysis of infrastructure as code", REVISAO, "Revisão sobre análise estática de IaC"),
    ("infrastructure as code: technology review", REVISAO, "Revisão de tecnologias de IaC"),
    ("survey on kubernetes misconfiguration", REVISAO, "Revisão sobre misconfigurations em Kubernetes"),
    # Tratam de IaC ou configuração, mas não classificam defeitos.
    ("on the automatic identification of misconfiguration errors", EXCLUIR, "Detecção de intrusão com ML; não classifica defeitos"),
    ("natural language processing-enabled configuration management", EXCLUIR, "Ferramenta de geração de configuração; não classifica defeitos"),
    ("predictive maintenance of infrastructure code", EXCLUIR, "Predição de defeitos; não classifica defeitos"),
    ("within-project defect prediction of infrastructure-as-code", EXCLUIR, "Predição de defeitos; não classifica defeitos"),
    ("singling the odd ones out", EXCLUIR, "Predição de defeitos; não classifica defeitos"),
    ("defuse: a data annotator", EXCLUIR, "Ferramenta de predição de defeitos"),
    ("semantic transformer-based detection of security misconfigurations", EXCLUIR, "Só segurança; detector com ML"),
    ("assessing the adoption of security policies", EXCLUIR, "Só segurança; adoção de boas práticas"),
    ("intellisa", EXCLUIR, "Só segurança; ferramenta para security smells"),
    ("security smell detection in dockerfiles", EXCLUIR, "Só segurança; ferramenta para security smells"),
    ("vulnerabilities in infrastructure as code", EXCLUIR, "Só segurança; tipos vêm das ferramentas SAST"),
    ("orchestrator armor", EXCLUIR, "Só segurança; avaliação de scanners"),
    ("cloud misconfiguration as a leading cause", EXCLUIR, "Só segurança; incidentes de nuvem, fora de IaC"),
    ("runtime detection of attacks and misconfigurations", EXCLUIR, "Só segurança; detecção em tempo de execução"),
    ("a decision-diagram framework for conflict detection", EXCLUIR, "Verificação formal de políticas de rede; não classifica defeitos"),
    ("policy-constrained llm repair for kubernetes", EXCLUIR, "Ferramenta de reparo; categorias só descrevem o conjunto de teste"),
    ("an empirical study on self-admitted technical debt in dockerfiles", EXCLUIR, "Classifica dívida técnica, sem defeitos"),
]


def titulo_normalizado(linha):
    # Títulos da Springer vêm com espaço não separável (\xa0) no lugar do espaço comum.
    return linha["Title"].replace("\xa0", " ").lower()


def sugerir(linha):
    titulo = titulo_normalizado(linha)
    doi = linha["DOI"].lower()
    if doi in CORPUS:
        return "Já no corpus", "Estudo do corpus inicial"
    if linha["Document Type"] == "Conference review":
        return EXCLUIR, "Anais inteiros, sem estudo próprio"
    for prefixo, sugestao, motivo in SUGESTOES:
        if titulo.startswith(prefixo):
            return sugestao, motivo
    return EXCLUIR, "Título fora do tema (não trata de defeitos em IaC)"


def main():
    entrada = sys.argv[1]
    pasta = os.path.dirname(os.path.abspath(__file__))
    saida = os.path.join(pasta, "planilha-selecao.csv")

    # Não sobrescrever decisões já gravadas pelo pesquisador.
    if os.path.exists(saida):
        with open(saida, encoding="utf-8-sig") as arquivo:
            for existente in csv.DictReader(arquivo):
                if existente["decisao_titulo_resumo"] or existente["decisao_leitura_completa"]:
                    sys.exit("planilha-selecao.csv já tem decisões; apague ou renomeie antes de gerar de novo")

    with open(entrada, encoding="utf-8-sig") as arquivo:
        linhas = list(csv.DictReader(arquivo))

    colunas = [
        "id", "ano", "titulo", "autores", "veiculo", "tipo", "doi", "resumo",
        "sugestao", "motivo_sugestao",
        "decisao_titulo_resumo", "decisao_leitura_completa", "justificativa",
    ]
    contagem = {}
    with open(saida, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)
        escritor.writeheader()
        numero = 0
        for linha in linhas:
            numero += 1
            sugestao, motivo = sugerir(linha)
            contagem[sugestao] = contagem.get(sugestao, 0) + 1
            escritor.writerow({
                "id": f"S{numero:03d}",
                "ano": linha["Year"],
                "titulo": linha["Title"],
                "autores": linha["Authors"],
                "veiculo": linha["Source title"],
                "tipo": linha["Document Type"],
                "doi": linha["DOI"],
                "resumo": linha.get("Abstract", ""),
                "sugestao": sugestao,
                "motivo_sugestao": motivo,
                "decisao_titulo_resumo": "",
                "decisao_leitura_completa": "",
                "justificativa": "",
            })

    print(f"{numero} linhas em {saida}")
    for sugestao in sorted(contagem):
        print(f"  {sugestao}: {contagem[sugestao]}")
    # Cada prefixo precisa casar com algum título; senão houve erro de digitação.
    titulos = []
    for linha in linhas:
        titulos.append(titulo_normalizado(linha))
    for prefixo, _, _ in SUGESTOES:
        achou = False
        for titulo in titulos:
            if titulo.startswith(prefixo):
                achou = True
        assert achou, f"Prefixo sem título correspondente: {prefixo}"


if __name__ == "__main__":
    main()
