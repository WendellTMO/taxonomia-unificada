"""Concordância entre a triagem humana cega e a sugestão do modelo de linguagem.

Uso: python3 selecao/concordancia.py
1. Na primeira execução, sorteia 60 registros do Scopus e do snowballing e gera
   selecao/concordancia-amostra.csv, sem a sugestão do modelo. A chave fica em
   selecao/concordancia-chave.csv. Preencha a coluna decisao_cega com Incluir ou Excluir
   lendo só o título e o resumo, sem abrir a chave nem as planilhas de triagem.
2. Na execução seguinte, com a coluna preenchida, calcula a concordância e o kappa de Cohen.
A amostra leva todos os registros que o modelo mandou para leitura completa ou em que a
decisão final divergiu da sugestão, completados por exclusões sorteadas com semente fixa.
"""
import csv
import os
import random
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))
AMOSTRA = os.path.join(PASTA, "concordancia-amostra.csv")
CHAVE = os.path.join(PASTA, "concordancia-chave.csv")
TAMANHO = 60
# Exclusões automáticas por regra, sem julgamento do modelo.
MOTIVOS_AUTOMATICOS = ["Fora do tema (sem termo de IaC", "Só existe no arXiv", "Decisão está em", "Estudo do corpus"]


def ler_csv(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        return list(csv.DictReader(arquivo))


def binario(texto):
    # Leitura completa conta como inclusão na triagem por título e resumo.
    if texto.startswith("Leitura completa") or texto.startswith("Incluir"):
        return "Incluir"
    return "Excluir"


def registros_julgados():
    registros = []
    for linha in ler_csv(os.path.join(PASTA, "planilha-selecao.csv")):
        if linha["motivo_sugestao"].startswith("Estudo do corpus"):
            continue
        registros.append({"id": "scopus-" + linha["id"], "titulo": linha["titulo"], "resumo": linha["resumo"],
                          "modelo": binario(linha["sugestao"]), "final": binario(linha["decisao_titulo_resumo"])})
    caminho = os.path.join(PASTA, "..", "snowballing", "planilha-snowballing.csv")
    for linha in ler_csv(caminho):
        automatico = False
        for motivo in MOTIVOS_AUTOMATICOS:
            if linha["motivo_sugestao"].startswith(motivo):
                automatico = True
        if automatico:
            continue
        registros.append({"id": "snowballing-" + linha["openalex_id"], "titulo": linha["titulo"], "resumo": linha["resumo"],
                          "modelo": binario(linha["sugestao"]), "final": binario(linha["decisao"])})
    return registros


def gerar_amostra():
    registros = registros_julgados()
    escolhidos = []
    restantes = []
    for registro in registros:
        if registro["modelo"] == "Incluir" or registro["modelo"] != registro["final"]:
            escolhidos.append(registro)
        else:
            restantes.append(registro)
    sorteio = random.Random(2026)
    escolhidos += sorteio.sample(restantes, TAMANHO - len(escolhidos))
    sorteio.shuffle(escolhidos)

    with open(AMOSTRA, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["id", "titulo", "resumo", "decisao_cega"])
        for registro in escolhidos:
            escritor.writerow([registro["id"], registro["titulo"], registro["resumo"], ""])
    with open(CHAVE, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["id", "sugestao_modelo", "decisao_final"])
        for registro in escolhidos:
            escritor.writerow([registro["id"], registro["modelo"], registro["final"]])
    print(len(registros), "registros julgados;", len(escolhidos), "na amostra em", AMOSTRA)


def kappa(pares):
    total = len(pares)
    iguais = 0
    humano_inclui = 0
    modelo_inclui = 0
    for humano, modelo in pares:
        if humano == modelo:
            iguais += 1
        if humano == "Incluir":
            humano_inclui += 1
        if modelo == "Incluir":
            modelo_inclui += 1
    observada = iguais / total
    esperada = (humano_inclui * modelo_inclui + (total - humano_inclui) * (total - modelo_inclui)) / (total * total)
    return observada, (observada - esperada) / (1 - esperada)


def calcular():
    chave = {}
    for linha in ler_csv(CHAVE):
        chave[linha["id"]] = linha["sugestao_modelo"]
    pares = []
    for linha in ler_csv(AMOSTRA):
        decisao = linha["decisao_cega"].strip().capitalize()
        if decisao not in ("Incluir", "Excluir"):
            sys.exit("decisao_cega vazia ou inválida em " + linha["id"] + "; use Incluir ou Excluir")
        pares.append((decisao, chave[linha["id"]]))
    observada, valor = kappa(pares)
    print(f"{len(pares)} registros; concordância {observada:.0%}; kappa de Cohen {valor:.2f}")


def main():
    if not os.path.exists(AMOSTRA):
        gerar_amostra()
        return
    calcular()


if __name__ == "__main__":
    # Autoteste do kappa: concordância total dá 1; metade ao acaso com margens iguais dá 0.
    assert kappa([("Incluir", "Incluir"), ("Excluir", "Excluir")])[1] == 1
    assert kappa([("Incluir", "Incluir"), ("Incluir", "Excluir"), ("Excluir", "Incluir"), ("Excluir", "Excluir")])[1] == 0
    main()
