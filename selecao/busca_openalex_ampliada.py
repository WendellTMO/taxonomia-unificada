"""Busca complementar no OpenAlex com os termos que a string do Scopus não cobria.

Uso: python3 selecao/busca_openalex_ampliada.py
Gera selecao/busca-openalex-ampliada.csv. Os termos são Chef, Pulumi, CloudFormation e
"configuration management", com os mesmos blocos de defeito e de taxonomia da string original.
O OpenAlex não aceita curinga (*), por isso as variações das palavras aparecem por extenso.
Registros já vistos em qualquer busca anterior saem antes da triagem.
"""
import csv
import os
import re
import sys
import urllib.parse

PASTA = os.path.dirname(os.path.abspath(__file__))
SNOWBALLING = os.path.join(PASTA, "..", "snowballing")
sys.path.insert(0, SNOWBALLING)
from snowballing_openalex import API, CAMPOS, buscar, doi_limpo, resumo_do_indice, so_arxiv, veiculo
from triagem_snowballing import TERMOS_IAC

CONSULTA = (
    '(chef OR pulumi OR cloudformation OR "configuration management") AND '
    "(defect OR defects OR bug OR bugs OR fault OR faults OR misconfiguration OR misconfigurations) AND "
    "(taxonomy OR taxonomies OR category OR categories OR categorization OR classification OR classify OR classifying)"
)
SAIDA = os.path.join(PASTA, "busca-openalex-ampliada.csv")


def titulo_normalizado(titulo):
    return re.sub(r"[^a-z0-9]", "", (titulo or "").lower())


def ler_csv(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        return list(csv.DictReader(arquivo))


def main():
    if os.path.exists(SAIDA):
        for linha in ler_csv(SAIDA):
            if linha["decisao"].strip():
                sys.exit("busca-openalex-ampliada.csv já tem decisões; apague ou renomeie antes de gerar de novo")

    # Tudo o que já apareceu: as duas rodadas de snowballing, Scopus, IEEE Xplore e ACM, e o corpus.
    vistos_ids = set()
    vistos_dois = set()
    vistos_titulos = set()
    for caminho in [os.path.join(SNOWBALLING, "candidatos.csv"), os.path.join(SNOWBALLING, "rodada2", "candidatos-rodada2.csv")]:
        for linha in ler_csv(caminho):
            vistos_ids.add(linha["openalex_id"])
            if linha["doi"]:
                vistos_dois.add(linha["doi"].lower())
            vistos_titulos.add(titulo_normalizado(linha["titulo"]))
    for nome in ["planilha-selecao.csv", "planilha-busca-complementar.csv"]:
        for linha in ler_csv(os.path.join(PASTA, nome)):
            if linha.get("doi"):
                vistos_dois.add(linha["doi"].lower())
            vistos_titulos.add(titulo_normalizado(linha.get("titulo")))
    for estudo in ler_csv(os.path.join(PASTA, "..", "extracao", "extracao-estudos.csv")):
        vistos_dois.add(estudo["doi"].lower())

    trabalhos = []
    cursor = "*"
    while cursor:
        url = (f"{API}/works?per-page=200&select={CAMPOS}&cursor={urllib.parse.quote(cursor)}"
               f"&filter=title_and_abstract.search:{urllib.parse.quote(CONSULTA)}")
        resposta = buscar(url)
        if cursor == "*":
            print("registros no OpenAlex:", resposta["meta"]["count"])
            if resposta["meta"]["count"] > 2000:
                sys.exit("consulta ampla demais para triagem manual")
        trabalhos += resposta["results"]
        cursor = resposta["meta"].get("next_cursor")
        if not resposta["results"]:
            break

    contagem = {}
    linhas = []
    for trabalho in trabalhos:
        chave = trabalho["id"].replace("https://openalex.org/", "")
        doi = doi_limpo(trabalho.get("doi"))
        titulo = trabalho.get("display_name") or ""
        resumo = resumo_do_indice(trabalho.get("abstract_inverted_index"))
        if chave in vistos_ids or (doi and doi.lower() in vistos_dois) or titulo_normalizado(titulo) in vistos_titulos:
            sugestao, motivo = "Já visto", "Apareceu em busca anterior"
        elif so_arxiv(trabalho):
            sugestao, motivo = "Excluir", "Só existe no arXiv"
        elif not TERMOS_IAC.search(titulo + " " + resumo):
            sugestao, motivo = "Excluir", "Fora do tema (sem termo de IaC no título e no resumo)"
        else:
            sugestao, motivo = "Triagem manual", "Decidir por título e resumo"
        contagem[sugestao] = contagem.get(sugestao, 0) + 1
        linhas.append({
            "openalex_id": chave, "doi": doi, "titulo": titulo, "ano": trabalho.get("publication_year") or "",
            "veiculo": veiculo(trabalho), "tipo": trabalho.get("type") or "", "resumo": resumo,
            "sugestao": sugestao, "motivo_sugestao": motivo, "decisao": "", "justificativa": "",
        })

    colunas = ["openalex_id", "doi", "titulo", "ano", "veiculo", "tipo", "resumo",
               "sugestao", "motivo_sugestao", "decisao", "justificativa"]
    with open(SAIDA, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)
        escritor.writeheader()
        escritor.writerows(linhas)

    print(len(linhas), "registros")
    for sugestao in sorted(contagem):
        print(f"  {sugestao}: {contagem[sugestao]}")
    assert sum(contagem.values()) == len(linhas)


if __name__ == "__main__":
    main()
