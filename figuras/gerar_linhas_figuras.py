"""Gera as linhas de dados das Figuras 2, 4 e 5 do artigo a partir dos CSVs.

Uso (na raiz do pacote): python3 figuras/gerar_linhas_figuras.py
Imprime as linhas no formato usado no código de cada figura.
As Figuras 1 e 3 usam números de snowballing/registro-snowballing.md e sintese/sensibilidade.md.
"""
import csv

NIVEL_CURTO = {
    "Script": "Script", "Execução de playbooks": "Script", "Scripts de teste": "Teste",
    "Ecossistema (módulos e ferramentas)": "Ecossistema", "Reconciliação de estado": "Reconciliação",
    "Orquestrador": "Orquestrador", "Orquestrador e reconciliação de estado": "Orquestrador",
    "Código gerado por LLM": "LLM",
}
PRINCIPAIS = ("Outage", "Crash", "Incorrect Operations")


def ler(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


# Figura 2: estudos por ano e nível.
contagem = {}
for r in ler("extracao/extracao-estudos.csv"):
    chave = (int(r["ano"]), NIVEL_CURTO[r["nivel"]])
    contagem[chave] = contagem.get(chave, 0) + 1
partes = []
total = 0
for (ano, nivel), n in sorted(contagem.items()):
    partes.append("{ano:%d, nivel:'%s', n:%d}" % (ano, nivel, n))
    total += n
assert total == 20, total
print("FIG2 [" + ",".join(partes) + "]")

# Figura 4: matriz categoria por nível, com origem e número de fontes.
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
print("FIG4 [" + ",".join(partes) + "]")

# Figura 5: consequências por categoria (Zhang et al., 2026a); as nove menores viram "outras".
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
print("FIG5 [" + ",".join(partes) + "]")
