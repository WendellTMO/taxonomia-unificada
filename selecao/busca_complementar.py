"""Junta a busca complementar no IEEE Xplore e na ACM e marca o que já foi visto.

Uso: python3 busca_complementar.py
Lê ieee-2026-11-21.csv e os três acm-*-2026-11-21.bib desta pasta e gera
planilha-busca-complementar.csv. Um registro conta como já visto quando o DOI ou o
título aparece no Scopus (planilha-selecao.csv), no snowballing (candidatos.csv) ou no corpus.
A coluna "sugestao" é a pré-triagem por título e resumo; a decisão é do pesquisador.
"""
import csv
import os
import re
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(PASTA, "..")
ARQUIVOS_ACM = [
    ("resumo", "acm-resumo-2026-11-21.bib"),
    ("título", "acm-titulo-2026-11-21.bib"),
    ("palavras-chave", "acm-palavras-chave-2026-11-21.bib"),
]
COLUNAS = ["id", "fonte", "ano", "titulo", "veiculo", "doi", "resumo", "ja_visto",
           "sugestao", "motivo_sugestao", "decisao_titulo_resumo", "decisao_leitura_completa", "justificativa"]

LEITURA = "Leitura completa"
EXCLUIR = "Excluir"
# Início do título normalizado -> (sugestão, motivo). Título novo fora da lista: "Excluir: fora do tema".
# Todos os registros novos ficaram fora do tema; os que tocam IaC, nuvem ou Kubernetes ganham motivo próprio.
SUGESTOES = [
    ("AI-Assisted Detection of Malicious Changes in Infrastructure-as-Code", EXCLUIR,
     "Detecção de mudanças maliciosas em IaC; não classifica defeitos"),
    ("LogDC: Problem Diagnosis for Declartively-Deployed Cloud Applications", EXCLUIR,
     "Diagnóstico por logs em Kubernetes; não classifica defeitos"),
    ("Automatic Detection of Security Deficiencies and Refactoring Advises", EXCLUIR,
     "Detecção de deficiências de segurança em microsserviços; não trata de IaC"),
    ("Enhancing ScoutSuite", EXCLUIR, "Remediação de misconfigurations de nuvem; não classifica defeitos de IaC"),
    ("Agentic Artificial Intelligence for Self-Healing Microservice", EXCLUIR, "Autorrecuperação em Kubernetes; não classifica defeitos"),
    ("Autonomous Infrastructure Healing", EXCLUIR, "Recuperação de incidentes em Kubernetes; não classifica defeitos"),
    ("Intelligent Leader Election for Kubernetes", EXCLUIR, "Eleição de líder em Kubernetes; não trata de defeitos"),
    ("Performance Analysis of Different Ingress Controllers", EXCLUIR, "Desempenho de ingress controllers; não trata de defeitos"),
    ("Proactive Ensemble Ml Autoscaling", EXCLUIR, "Autoescalonamento; não trata de defeitos"),
    ("Artificial Intelligence in Cloud Security and Container", EXCLUIR, "Visão geral de segurança em contêineres; não classifica defeitos de IaC"),
]


def normalizar(titulo):
    return re.sub(r"[^a-z0-9]", "", titulo.lower())


def doi_limpo(doi):
    return doi.strip().lower().replace("https://doi.org/", "")


def ler_csv(caminho, codificacao):
    with open(caminho, encoding=codificacao) as arquivo:
        return list(csv.DictReader(arquivo))


def ler_bib(caminho):
    """Lê o BibTeX exportado pela ACM, que traz um campo por linha."""
    entradas = []
    atual = None
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            if linha.startswith("@"):
                atual = {}
                entradas.append(atual)
                continue
            campo = re.match(r"\s*(\w+)\s*=\s*\{(.*)\},?\s*$", linha)
            if atual is not None and campo:
                atual[campo.group(1).lower()] = campo.group(2).replace("{", "").replace("}", "")
    for entrada in entradas:
        assert entrada.get("title"), caminho
    return entradas


def ja_vistos():
    dois = {}
    titulos = {}
    fontes = [
        ("Scopus", "selecao/planilha-selecao.csv", "doi", "titulo", "utf-8-sig"),
        ("snowballing", "snowballing/candidatos.csv", "doi", "titulo", "utf-8"),
        ("corpus", "extracao/extracao-estudos.csv", "doi", "referencia", "utf-8"),
    ]
    for nome, relativo, coluna_doi, coluna_titulo, codificacao in fontes:
        for linha in ler_csv(os.path.join(RAIZ, relativo), codificacao):
            if linha[coluna_doi].strip():
                dois.setdefault(doi_limpo(linha[coluna_doi]), nome)
            titulos.setdefault(normalizar(linha[coluna_titulo]), nome)
    return dois, titulos


def sugerir(titulo):
    chave = normalizar(titulo)
    for inicio, sugestao, motivo in SUGESTOES:
        if chave.startswith(normalizar(inicio)):
            return sugestao, motivo
    return EXCLUIR, "Fora do tema: não classifica defeitos de IaC"


def main():
    saida = os.path.join(PASTA, "planilha-busca-complementar.csv")
    if os.path.exists(saida):
        for linha in ler_csv(saida, "utf-8-sig"):
            if linha["decisao_titulo_resumo"].strip() or linha["decisao_leitura_completa"].strip():
                sys.exit("planilha-busca-complementar.csv já tem decisões; apague ou renomeie antes de gerar de novo")

    registros = []
    for linha in ler_csv(os.path.join(PASTA, "ieee-2026-11-21.csv"), "utf-8-sig"):
        registros.append({"fonte": "IEEE", "ano": linha["Publication Year"], "titulo": linha["Document Title"],
                          "veiculo": linha["Publication Title"], "doi": doi_limpo(linha["DOI"]),
                          "resumo": linha["Abstract"]})
    for campo, nome in ARQUIVOS_ACM:
        for entrada in ler_bib(os.path.join(PASTA, nome)):
            registros.append({"fonte": f"ACM ({campo})", "ano": entrada.get("year", ""),
                              "titulo": entrada.get("title", ""),
                              "veiculo": entrada.get("booktitle", entrada.get("journal", "")),
                              "doi": doi_limpo(entrada.get("doi", "")), "resumo": entrada.get("abstract", "")})

    dois, titulos = ja_vistos()
    vistos_aqui = {}
    linhas = []
    for numero, registro in enumerate(registros, start=1):
        chave = registro["doi"] or normalizar(registro["titulo"])
        visto = dois.get(registro["doi"]) or titulos.get(normalizar(registro["titulo"]))
        if not visto and chave in vistos_aqui:
            visto = "repetido em " + vistos_aqui[chave]
        vistos_aqui.setdefault(chave, registro["fonte"])
        registro["id"] = f"B{numero:03d}"
        registro["ja_visto"] = visto or ""
        if visto:
            registro["sugestao"], registro["motivo_sugestao"] = "Já visto", visto
        else:
            registro["sugestao"], registro["motivo_sugestao"] = sugerir(registro["titulo"])
        registro["decisao_titulo_resumo"] = ""
        registro["decisao_leitura_completa"] = ""
        registro["justificativa"] = ""
        linhas.append(registro)

    with open(saida, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=COLUNAS)
        escritor.writeheader()
        escritor.writerows(linhas)

    contagem = {}
    for linha in linhas:
        contagem[linha["sugestao"]] = contagem.get(linha["sugestao"], 0) + 1
    print(f"{len(linhas)} registros: {contagem}")


if __name__ == "__main__":
    main()
