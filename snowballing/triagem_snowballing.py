"""Pré-triagem dos candidatos do snowballing.

Uso: python3 triagem_snowballing.py
Lê candidatos.csv e gera planilha-snowballing.csv com uma sugestão e o motivo
para cada candidato. As colunas de decisão ficam para o pesquisador.

Regras, na ordem:
1. DOI do corpus: já no corpus.
2. DOI dos 150 do Scopus: já triado no Scopus.
3. Só existe no arXiv: excluído (a revisão não aceita arXiv).
4. Sem nenhum termo de IaC no título e no resumo: fora do tema.
5. Decisões manuais por título e resumo (lista DECISOES).
6. O resto trata de IaC sem classificar defeitos, ou não tem resumo e o título basta.
"""
import csv
import os
import re
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))

TERMOS_IAC = re.compile(
    r"infrastructure[- ]as[- ]code|\biac\b|terraform|ansible|puppet|\bchef\b|kubernetes|\bk8s\b|helm|"
    r"pulumi|cloudformation|configuration management|configuration script|deployment script|docker|"
    r"orchestrat|devops|misconfigur|cloud configuration",
    re.IGNORECASE,
)

LEITURA = "Leitura completa"
REVISAO = "Excluir (revisão, usar na fundamentação)"
EXCLUIR = "Excluir"

# OpenAlex ID -> (sugestão, motivo), decididos pelo título e pelo resumo.
DECISOES = {
    "W4402442668": (LEITURA, "Estuda 210 bugs de 36 operators do Kubernetes: causas, manifestações, impacto e correção"),
    "W4415035879": (LEITURA, "Classifica 1.411 falhas de execução de Ansible gerado por LLM (nível código gerado por LLM)"),
    "W4412129645": (LEITURA, "Base de padrões de defeito de configuração em orquestração, comparada com tickets da Huawei Cloud; conferir número de páginas (DSN-S)"),
    "W4390412078": (LEITURA, "Sem resumo no OpenAlex; título indica categoria de problema em scripts Ansible; conferir se é só segurança"),
    "W4386214431": (REVISAO, "SoK sobre análise estática de configuração em IaC"),
    "W2963995913": (EXCLUIR, "Propriedades de código ligadas a defeitos, sem classificação de defeitos"),
    "W3030599819": (EXCLUIR, "Anti-patterns de processo de desenvolvimento, sem classificação de defeitos"),
    "W2809228306": (EXCLUIR, "Simpósio de doutorado (ICSE Companion), resumo da tese; menos de 4 páginas"),
    "W2807298173": (EXCLUIR, "Características textuais de scripts defeituosos, sem classificação de defeitos"),
    "W3179169340": (EXCLUIR, "Artigo de posição, só segurança"),
    "W4405218909": (EXCLUIR, "Só segurança; varredura de componentes expostos na internet"),
    "W4372262732": (EXCLUIR, "Falhas de interação entre sistemas de nuvem, fora de IaC"),
    "W4387321514": (EXCLUIR, "Ferramenta de teste de operators; não propõe classificação"),
    "W4403536606": (EXCLUIR, "Ferramenta de reparo de falhas de implantação"),
    "W7166530374": (EXCLUIR, "Avalia ferramentas de segurança para Kubernetes; guardar para a QP de ferramentas do ESEM"),
    "W7166708768": (EXCLUIR, "Ferramenta de detecção de problemas de compatibilidade de SO"),
    "W7153273010": (EXCLUIR, "Teste metamórfico de motores de IaC; ferramenta"),
    "W7202345681": (EXCLUIR, "Só segurança; regressão em reparo por LLM"),
    "W7220928653": (EXCLUIR, "Fluxo de geração e reparo com LLM; ferramenta"),
    "W2029039689": (EXCLUIR, "Erros de configuração em sistemas (MySQL, Apache), fora de IaC"),
    "W1999524255": (EXCLUIR, "Bugs em sistemas de build, fora de IaC"),
    "W4401201563": (EXCLUIR, "Misconfigurations em ROS, fora de IaC"),
    "W4401543557": (EXCLUIR, "Smells em manifestos gerados por IA, sem classificação de defeitos"),
    "W7125925649": (EXCLUIR, "Só segurança"),
    "W4415344456": (EXCLUIR, "Só segurança"),
}


def doi_set(caminho, coluna, codificacao):
    resultado = set()
    with open(caminho, encoding=codificacao) as arquivo:
        for linha in csv.DictReader(arquivo):
            if linha[coluna]:
                resultado.add(linha[coluna].lower())
    return resultado


def sugerir(candidato, corpus, scopus):
    doi = candidato["doi"]
    if doi and doi in corpus:
        return "Já no corpus", "Estudo do corpus"
    if doi and doi in scopus:
        return "Já triado no Scopus", "Decisão está em selecao/planilha-selecao.csv"
    if candidato["so_arxiv"] == "sim":
        return EXCLUIR, "Só existe no arXiv"
    if candidato["openalex_id"] in DECISOES:
        return DECISOES[candidato["openalex_id"]]
    if not TERMOS_IAC.search(candidato["titulo"] + " " + candidato["resumo"]):
        return EXCLUIR, "Fora do tema (sem termo de IaC no título e no resumo)"
    return EXCLUIR, "Trata de IaC, sem classificação de defeitos"


def main():
    corpus = doi_set(os.path.join(PASTA, "..", "extracao", "extracao-estudos.csv"), "doi", "utf-8")
    scopus = doi_set(os.path.join(PASTA, "..", "selecao", "planilha-selecao.csv"), "doi", "utf-8-sig")

    with open(os.path.join(PASTA, "candidatos.csv"), encoding="utf-8") as arquivo:
        candidatos = list(csv.DictReader(arquivo))

    saida = os.path.join(PASTA, "planilha-snowballing.csv")
    if os.path.exists(saida):
        with open(saida, encoding="utf-8-sig") as arquivo:
            for linha in csv.DictReader(arquivo):
                if linha["decisao"].strip():
                    sys.exit("planilha-snowballing.csv já tem decisões; apague ou renomeie antes de gerar de novo")

    colunas = list(candidatos[0].keys()) + ["sugestao", "motivo_sugestao", "decisao", "justificativa"]
    contagem = {}
    ids_vistos = set()
    with open(os.path.join(PASTA, "planilha-snowballing.csv"), "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)
        escritor.writeheader()
        for candidato in candidatos:
            ids_vistos.add(candidato["openalex_id"])
            sugestao, motivo = sugerir(candidato, corpus, scopus)
            contagem[sugestao] = contagem.get(sugestao, 0) + 1
            linha = dict(candidato)
            linha["sugestao"] = sugestao
            linha["motivo_sugestao"] = motivo
            linha["decisao"] = ""
            linha["justificativa"] = ""
            escritor.writerow(linha)

    print(len(candidatos), "candidatos")
    for sugestao in sorted(contagem):
        print(f"  {sugestao}: {contagem[sugestao]}")
    # Toda decisão manual precisa apontar para um candidato que existe.
    for id_openalex in DECISOES:
        assert id_openalex in ids_vistos, f"ID sem candidato: {id_openalex}"


if __name__ == "__main__":
    main()
