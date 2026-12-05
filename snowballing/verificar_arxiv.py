"""Procura versão publicada para os candidatos que o OpenAlex só conhece pelo arXiv.

Uso: python3 verificar_arxiv.py
Lê candidatos.csv e gera arxiv-verificacao.csv. Para cada candidato só do arXiv,
busca no Crossref e no OpenAlex um trabalho com o mesmo título e DOI fora do arXiv
(10.48550). O resultado precisa de conferência manual: título igual não garante
que é o mesmo artigo.
"""
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

PASTA = os.path.dirname(os.path.abspath(__file__))


def buscar(url):
    # Cinco tentativas com espera crescente, porque as APIs devolvem 429 quando a consulta é rápida demais.
    for tentativa in range(5):
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": "revisao-snowballing/1.0"})
            with urllib.request.urlopen(pedido, timeout=60) as resposta:
                return json.loads(resposta.read().decode("utf-8"))
        except Exception as erro:
            if tentativa == 4:
                print("  falhou:", erro)
                return None
            time.sleep(5 * (tentativa + 1))


def normalizar(titulo):
    titulo = titulo.lower()
    titulo = re.sub(r"[^a-z0-9 ]", " ", titulo)
    return " ".join(titulo.split())


def no_crossref(titulo):
    achados = []
    url = "https://api.crossref.org/works?rows=5&select=DOI,title,container-title,type,issued&query.bibliographic=" + urllib.parse.quote(titulo)
    dados = buscar(url)
    if not dados:
        return achados
    for item in dados["message"]["items"]:
        titulos = item.get("title") or [""]
        doi = item["DOI"].lower()
        if doi.startswith("10.48550"):
            continue
        if normalizar(titulos[0]) == normalizar(titulo):
            veiculo = (item.get("container-title") or [""])[0]
            ano = item.get("issued", {}).get("date-parts", [[None]])[0][0]
            achados.append(f"{doi} | {veiculo} | {ano} | {item.get('type')}")
    return achados


def no_openalex(titulo):
    achados = []
    filtro = "title.search:" + titulo.replace(",", " ").replace(":", " ")
    url = "https://api.openalex.org/works?per-page=10&select=id,doi,display_name,primary_location,publication_year&filter=" + urllib.parse.quote(filtro)
    dados = buscar(url)
    if not dados:
        return achados
    for item in dados["results"]:
        doi = (item.get("doi") or "").lower().replace("https://doi.org/", "")
        if not doi or doi.startswith("10.48550"):
            continue
        if normalizar(item.get("display_name") or "") == normalizar(titulo):
            fonte = ((item.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
            achados.append(f"{doi} | {fonte} | {item.get('publication_year')}")
    return achados


def main():
    with open(os.path.join(PASTA, "candidatos.csv"), encoding="utf-8") as arquivo:
        candidatos = list(csv.DictReader(arquivo))

    saida = os.path.join(PASTA, "arxiv-verificacao.csv")
    with open(saida, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["openalex_id", "titulo", "ano", "crossref", "openalex"])
        total = 0
        com_versao = 0
        for candidato in candidatos:
            if candidato["so_arxiv"] != "sim":
                continue
            total += 1
            titulo = candidato["titulo"]
            crossref = no_crossref(titulo)
            openalex = no_openalex(titulo)
            if crossref or openalex:
                com_versao += 1
            escritor.writerow([candidato["openalex_id"], titulo, candidato["ano"], " ;; ".join(crossref), " ;; ".join(openalex)])
            time.sleep(1.5)
    print(f"{total} só no arXiv; {com_versao} com possível versão publicada")


if __name__ == "__main__":
    main()
