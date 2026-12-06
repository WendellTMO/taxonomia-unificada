"""Pontuação de qualidade dos 20 estudos, a partir dos campos de extracao/extracao-estudos.csv.

Uso: python3 sintese/qualidade.py
Cada critério vale 1, 0,5 ou 0. As notas abaixo seguem os campos num_avaliadores, concordancia,
validacao_externa, pacote_replicacao e fonte_dados de cada estudo. Gera sintese/qualidade.csv.
  avaliadores: mais de um avaliador na codificação (1); um avaliador, automática ou não informado (0)
  concordancia: coeficiente medido (1); consenso sem coeficiente (0,5); não medida (0)
  validacao: validação externa da taxonomia (1); apenas indireta (0,5); nenhuma (0)
  pacote: pacote de replicação indicado no artigo (1); sem indicação no artigo (0)
  dados: defeitos reais (1); documentação das ferramentas, no todo ou em parte (0,5)
"""
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))
CRITERIOS = ["avaliadores", "concordancia", "validacao", "pacote", "dados"]

# estudo_id: avaliadores, concordancia, validacao, pacote, dados
NOTAS = {
    "C01": (1, 1, 1, 1, 1),
    "C02": (1, 1, 0.5, 1, 1),
    "C03": (1, 1, 1, 1, 1),
    "C04": (1, 0.5, 1, 1, 1),
    "C05": (0, 0, 1, 1, 1),
    "C06": (1, 1, 1, 1, 1),
    "C07": (0, 0, 0, 0, 1),
    "C08": (1, 0.5, 0, 1, 1),
    "C09": (0, 0, 1, 1, 1),
    "C10": (1, 1, 1, 1, 1),
    "C11": (1, 1, 0, 1, 1),
    "S009": (0, 0, 1, 1, 1),
    "S014": (0, 0, 0, 0, 0.5),
    "S085": (1, 0.5, 0, 0, 1),
    "S134": (0, 0, 1, 1, 1),
    "W4402442668": (1, 0.5, 0, 1, 1),
    "W4415035879": (0, 0, 0, 1, 1),
    "W4412129645": (0, 0, 1, 0, 0.5),
    "W7125925649": (1, 0.5, 0, 1, 1),
    "W4368408077": (0, 0, 0, 1, 1),
}


def main():
    with open(os.path.join(PASTA, "..", "extracao", "extracao-estudos.csv"), encoding="utf-8-sig") as arquivo:
        estudos = list(csv.DictReader(arquivo))
    assert len(estudos) == len(NOTAS), "todo estudo do corpus precisa de nota"

    linhas = []
    for estudo in estudos:
        notas = NOTAS[estudo["id"]]
        linha = {"estudo_id": estudo["id"], "referencia": estudo["referencia"] + " (" + estudo["ano"] + ")"}
        for criterio, nota in zip(CRITERIOS, notas):
            linha[criterio] = nota
        linha["total"] = sum(notas)
        linhas.append(linha)

    with open(os.path.join(PASTA, "qualidade.csv"), "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["estudo_id", "referencia"] + CRITERIOS + ["total"])
        escritor.writeheader()
        escritor.writerows(linhas)

    totais = []
    for linha in linhas:
        totais.append(linha["total"])
    print("média", round(sum(totais) / len(totais), 2), "mínimo", min(totais), "máximo", max(totais))
    for criterio in CRITERIOS:
        cheios = 0
        for linha in linhas:
            if linha[criterio] == 1:
                cheios += 1
        print(criterio, "nota 1 em", cheios, "estudos")
    # Mesmas contagens da Seção 6.1 do artigo.
    com_coeficiente = 0
    com_pacote = 0
    sem_validacao = 0
    for linha in linhas:
        if linha["concordancia"] == 1:
            com_coeficiente += 1
        if linha["pacote"] == 1:
            com_pacote += 1
        if linha["validacao"] == 0:
            sem_validacao += 1
    assert com_coeficiente == 6 and com_pacote == 16 and sem_validacao == 9

if __name__ == "__main__":
    main()
