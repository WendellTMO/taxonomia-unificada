"""Segunda rodada de snowballing, a partir dos 5 estudos que entraram depois da primeira.

Uso: python3 snowballing/snowballing_rodada2.py
Gera snowballing/rodada2/brutos/<id>.json e snowballing/rodada2/candidatos-rodada2.csv.
Cada candidato novo recebe uma sugestão pelas mesmas regras automáticas da primeira rodada.
Registros já vistos em qualquer busca anterior saem antes da triagem.
"""
import csv
import json
import os
import re
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PASTA)
from snowballing_openalex import API, buscar, buscar_citantes, buscar_por_ids, doi_limpo, resumo_do_indice, so_arxiv, veiculo
from triagem_snowballing import TERMOS_IAC

# Estudos incluídos depois da primeira rodada: 3 do snowballing e 2 da segunda leitura.
SEMENTES = ["W4402442668", "W4412129645", "W4415035879", "W7125925649", "W4368408077"]
SAIDA = os.path.join(PASTA, "rodada2")


def titulo_normalizado(titulo):
    return re.sub(r"[^a-z0-9]", "", (titulo or "").lower())


def ler_csv(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        return list(csv.DictReader(arquivo))


def main():
    os.makedirs(os.path.join(SAIDA, "brutos"), exist_ok=True)

    # Tudo o que já apareceu: candidatos da primeira rodada, Scopus, IEEE Xplore e ACM, e o corpus.
    vistos_ids = set()
    vistos_dois = set()
    vistos_titulos = set()
    for linha in ler_csv(os.path.join(PASTA, "candidatos.csv")):
        vistos_ids.add(linha["openalex_id"])
        if linha["doi"]:
            vistos_dois.add(linha["doi"].lower())
        vistos_titulos.add(titulo_normalizado(linha["titulo"]))
    for nome in ["planilha-selecao.csv", "planilha-busca-complementar.csv"]:
        for linha in ler_csv(os.path.join(PASTA, "..", "selecao", nome)):
            if linha.get("doi"):
                vistos_dois.add(linha["doi"].lower())
            vistos_titulos.add(titulo_normalizado(linha.get("titulo")))
    estudos = ler_csv(os.path.join(PASTA, "..", "extracao", "extracao-estudos.csv"))
    doi_por_id = {}
    for estudo in estudos:
        doi_por_id[estudo["id"]] = estudo["doi"].lower()
        vistos_dois.add(estudo["doi"].lower())
        vistos_ids.add(estudo["id"])

    candidatos = {}
    for id_semente in SEMENTES:
        doi = doi_por_id[id_semente]
        semente = buscar(f"{API}/works/doi:{doi}?select=id,display_name,referenced_works")
        id_curto = semente["id"].replace("https://openalex.org/", "")
        ids_referencias = []
        for referencia in semente.get("referenced_works") or []:
            ids_referencias.append(referencia.replace("https://openalex.org/", ""))
        referencias = buscar_por_ids(ids_referencias)
        citantes = buscar_citantes(id_curto)
        print(f"{id_semente}: backward {len(referencias)}, forward {len(citantes)}")
        with open(os.path.join(SAIDA, "brutos", f"{id_semente}.json"), "w", encoding="utf-8") as arquivo:
            json.dump({"semente": semente, "backward": referencias, "forward": citantes}, arquivo, ensure_ascii=False)
        for direcao, lista in (("backward", referencias), ("forward", citantes)):
            for trabalho in lista:
                chave = trabalho["id"].replace("https://openalex.org/", "")
                if chave not in candidatos:
                    candidatos[chave] = {"trabalho": trabalho, "direcoes": set(), "sementes": set()}
                candidatos[chave]["direcoes"].add(direcao)
                candidatos[chave]["sementes"].add(id_semente)

    contagem = {}
    linhas = []
    for chave in sorted(candidatos):
        trabalho = candidatos[chave]["trabalho"]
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
            sugestao, motivo = "Triagem manual", "Trata de IaC; decidir por título e resumo"
        contagem[sugestao] = contagem.get(sugestao, 0) + 1
        linhas.append({
            "openalex_id": chave, "doi": doi, "titulo": titulo, "ano": trabalho.get("publication_year") or "",
            "veiculo": veiculo(trabalho), "direcao": "+".join(sorted(candidatos[chave]["direcoes"])),
            "sementes": " ".join(sorted(candidatos[chave]["sementes"])), "resumo": resumo,
            "sugestao": sugestao, "motivo_sugestao": motivo, "decisao": "", "justificativa": "",
        })

    with open(os.path.join(SAIDA, "candidatos-rodada2.csv"), "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(linhas[0].keys()))
        escritor.writeheader()
        escritor.writerows(linhas)

    print(len(linhas), "candidatos únicos")
    for sugestao in sorted(contagem):
        print(f"  {sugestao}: {contagem[sugestao]}")
    assert sum(contagem.values()) == len(linhas)


if __name__ == "__main__":
    main()
