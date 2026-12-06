"""Gera as linhas de dados das Figuras A1 e A2 do artigo a partir dos CSVs.

Uso (na raiz do pacote): python3 figuras/gerar_linhas_figuras.py
Imprime as linhas no formato usado no código de cada figura.
As Figuras 1 e 2 usam números de snowballing/registro-snowballing.md e sintese/sensibilidade.md.
"""
import csv

PRINCIPAIS = ("Outage", "Crash", "Incorrect Operations")


def ler(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


# Figura A1: matriz categoria por nível, com origem e número de fontes.
origem = {}
fontes = {}
for r in ler("sintese/taxonomia-unificada.csv"):
    origem[r["categoria"]] = "G8" if r["origem"] == "Gang of Eight" else "Nova"
    fontes[r["categoria"]] = r["num_fontes"]
partes = []
for r in ler("sintese/matriz-categoria-nivel.csv"):
    c = r["categoria"]
    partes.append("{cat:'%s', origem:'%s', fontes:%s, script:%s, teste:%s, eco:%s, rec:%s, orq:%s, llm:%s}" % (
        c, origem[c], fontes[c], r["Script"], r["Teste"], r["Ecossistema"],
        r["Reconciliação de estado"], r["Orquestrador"], r["Código gerado por LLM"]))
assert len(partes) == 19, len(partes)
print("FIGURA_A1 [" + ",".join(partes) + "]")

# Figura A2: consequências por categoria (Zhang et al., 2026a); as nove menores viram "outras".
partes = []
total = 0
for r in ler("sintese/matriz-categoria-consequencia.csv"):
    outras = 0
    for coluna, valor in r.items():
        if coluna == "categoria":
            continue
        total += int(valor)
        if coluna not in PRINCIPAIS:
            outras += int(valor)
    partes.append("{cat:'%s', outage:%s, crash:%s, incorreta:%s, outras:%d}" % (
        r["categoria"], r["Outage"], r["Crash"], r["Incorrect Operations"], outras))
assert total == 719, total
print("FIGURA_A2 [" + ",".join(partes) + "]")
