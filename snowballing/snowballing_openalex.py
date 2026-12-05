"""Snowballing backward e forward dos estudos do corpus usando o OpenAlex.

Uso: python3 snowballing_openalex.py
Lê os DOIs de ../extracao/extracao-estudos.csv e gera, nesta pasta:
- brutos/<id>.json: respostas do OpenAlex de cada semente (para replicação)
- candidatos.csv: um registro por trabalho encontrado, sem repetição

Backward = trabalhos que a semente cita (referenced_works).
Forward = trabalhos que citam a semente (filtro cites:).
"""
import csv
import json
import os
import time
import urllib.parse
import urllib.request

API = "https://api.openalex.org"
CAMPOS = "id,doi,display_name,publication_year,type,primary_location,abstract_inverted_index,cited_by_count,locations"
PASTA = os.path.dirname(os.path.abspath(__file__))


def buscar(url):
    # Três tentativas, porque a API às vezes devolve erro transitório.
    for tentativa in range(3):
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": "revisao-snowballing/1.0"})
            with urllib.request.urlopen(pedido, timeout=60) as resposta:
                return json.loads(resposta.read().decode("utf-8"))
        except Exception as erro:
            if tentativa == 2:
                raise
            print("  erro, tentando de novo:", erro)
            time.sleep(3)


def resumo_do_indice(indice):
    if not indice:
        return ""
    posicoes = {}
    for palavra, lista in indice.items():
        for posicao in lista:
            posicoes[posicao] = palavra
    palavras = []
    for posicao in sorted(posicoes):
        palavras.append(posicoes[posicao])
    return " ".join(palavras)


def doi_limpo(doi):
    if not doi:
        return ""
    return doi.lower().replace("https://doi.org/", "")


def so_arxiv(trabalho):
    # Verdadeiro quando todas as cópias conhecidas do trabalho estão no arXiv.
    locais = trabalho.get("locations") or []
    if not locais:
        return False
    for local in locais:
        fonte = local.get("source") or {}
        nome = (fonte.get("display_name") or "").lower()
        if "arxiv" not in nome:
            return False
    return True


def veiculo(trabalho):
    local = trabalho.get("primary_location") or {}
    fonte = local.get("source") or {}
    return fonte.get("display_name") or ""


def buscar_por_ids(ids):
    trabalhos = []
    inicio = 0
    while inicio < len(ids):
        lote = ids[inicio:inicio + 50]
        filtro = "openalex_id:" + "|".join(lote)
        url = f"{API}/works?filter={urllib.parse.quote(filtro)}&per-page=50&select={CAMPOS}"
        dados = buscar(url)
        for trabalho in dados["results"]:
            trabalhos.append(trabalho)
        inicio += 50
    return trabalhos


def buscar_citantes(id_curto):
    trabalhos = []
    cursor = "*"
    while cursor:
        url = f"{API}/works?filter=cites:{id_curto}&per-page=200&cursor={urllib.parse.quote(cursor)}&select={CAMPOS}"
        dados = buscar(url)
        for trabalho in dados["results"]:
            trabalhos.append(trabalho)
        cursor = dados["meta"].get("next_cursor")
        if not dados["results"]:
            cursor = None
    return trabalhos


def main():
    os.makedirs(os.path.join(PASTA, "brutos"), exist_ok=True)

    sementes = []
    with open(os.path.join(PASTA, "..", "extracao", "extracao-estudos.csv"), encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            sementes.append((linha["id"], linha["doi"].lower()))

    candidatos = {}
    for id_semente, doi in sementes:
        print(id_semente, doi)
        semente = buscar(f"{API}/works/doi:{doi}?select=id,display_name,referenced_works")
        id_curto = semente["id"].replace("https://openalex.org/", "")

        ids_referencias = []
        for referencia in semente.get("referenced_works") or []:
            ids_referencias.append(referencia.replace("https://openalex.org/", ""))
        referencias = buscar_por_ids(ids_referencias)
        citantes = buscar_citantes(id_curto)
        print(f"  backward {len(referencias)} de {len(ids_referencias)}; forward {len(citantes)}")

        with open(os.path.join(PASTA, "brutos", f"{id_semente}.json"), "w", encoding="utf-8") as arquivo:
            json.dump({"semente": semente, "backward": referencias, "forward": citantes}, arquivo, ensure_ascii=False)

        for direcao, lista in (("backward", referencias), ("forward", citantes)):
            for trabalho in lista:
                chave = trabalho["id"]
                if chave not in candidatos:
                    candidatos[chave] = {"trabalho": trabalho, "direcoes": set(), "sementes": set()}
                candidatos[chave]["direcoes"].add(direcao)
                candidatos[chave]["sementes"].add(id_semente)

    colunas = ["openalex_id", "doi", "titulo", "ano", "veiculo", "tipo", "so_arxiv",
               "direcao", "sementes", "num_sementes", "citacoes", "resumo"]
    with open(os.path.join(PASTA, "candidatos.csv"), "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas)
        escritor.writeheader()
        for chave in sorted(candidatos):
            item = candidatos[chave]
            trabalho = item["trabalho"]
            escritor.writerow({
                "openalex_id": chave.replace("https://openalex.org/", ""),
                "doi": doi_limpo(trabalho.get("doi")),
                "titulo": trabalho.get("display_name") or "",
                "ano": trabalho.get("publication_year") or "",
                "veiculo": veiculo(trabalho),
                "tipo": trabalho.get("type") or "",
                "so_arxiv": "sim" if so_arxiv(trabalho) else "não",
                "direcao": "+".join(sorted(item["direcoes"])),
                "sementes": " ".join(sorted(item["sementes"])),
                "num_sementes": len(item["sementes"]),
                "citacoes": trabalho.get("cited_by_count") or 0,
                "resumo": resumo_do_indice(trabalho.get("abstract_inverted_index")),
            })
    print(len(candidatos), "candidatos únicos")


if __name__ == "__main__":
    main()
