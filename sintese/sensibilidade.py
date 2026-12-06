"""Análises de sensibilidade da síntese (resposta ao parecer crítico).

Uso: python3 sensibilidade.py
Lê mapeamento.csv e ../extracao/c03-consequencias.csv e gera sensibilidade.md com:
1. Os 69% por tipo de correspondência.
2. Idempotency ampliada contra Idempotency e State Reconciliation separadas.
3. QP3 com dois destinos: consequências no primeiro destino contra nos dois.
4. Recorrência por grupo de pesquisa.
5. Categorias mais recorrentes em subconjuntos do corpus.
"""
import csv
import os

from sintese import EXTRACAO, GANG_OF_EIGHT, LINHAGEM, NIVEL, PASTA, TECNOLOGIA, ler

# Grupo de pesquisa de cada estudo (pelo autor sênior comum ou pela instituição).
GRUPO = {
    "C01": "Rahman", "C03": "Rahman", "C06": "Rahman", "C07": "Rahman", "C10": "Rahman", "C11": "Rahman",
    "W4415035879": "Rahman", "C02": "UFCG", "C08": "JADS", "S014": "JADS", "C04": "ETH Zurich",
    "C05": "UFF", "C09": "ANU", "S009": "Napoli", "S085": "Laval", "S134": "Moratuwa",
    "W4402442668": "ISCAS", "W4412129645": "Fudan", "W7125925649": "IIE CAS", "W4368408077": "UCSC",
}
SEM_LINHAGEM = ("C01", "C02")
NASIRI = "S014"
SUN = "W4412129645"  # KubeChecker; com Nasiri, os dois estudos baseados em documentação
SUBS_ESTADO = ("State Inference", "Reconciliation Logic", "Inventory")


def destinos_tipo_defeito(mapeamento):
    """Devolve {(estudo, origem): [linhas de tipo de defeito]} na ordem do arquivo."""
    resultado = {}
    for linha in mapeamento:
        if linha["eixo"] != "Tipo de defeito":
            continue
        chave = (linha["estudo_id"], linha["categoria_origem"])
        resultado.setdefault(chave, []).append(linha)
    return resultado


def separar_estado(linha):
    """Na alternativa, a parte de estado de Idempotency vira State Reconciliation."""
    if linha["categoria_unificada"] != "Idempotency":
        return linha["categoria_unificada"]
    subs = linha["subcategoria_unificada"].split("; ")
    for sub in subs:
        if sub in SUBS_ESTADO:
            return "State Reconciliation"
    return "Idempotency"


def proporcao_gang(destinos, categoria_de):
    no_gang = 0
    total = 0
    for (estudo, _), linhas in destinos.items():
        if estudo in SEM_LINHAGEM:
            continue
        total += 1
        todos = True
        for linha in linhas:
            if categoria_de(linha) not in GANG_OF_EIGHT:
                todos = False
        if todos:
            no_gang += 1
    return no_gang, total


def fontes_e_niveis(mapeamento, categoria_de, estudos_validos=None):
    fontes = {}
    niveis = {}
    for linha in mapeamento:
        if linha["eixo"] != "Tipo de defeito":
            continue
        estudo = linha["estudo_id"]
        if estudos_validos is not None and estudo not in estudos_validos:
            continue
        categoria = categoria_de(linha)
        fontes.setdefault(categoria, set()).add(LINHAGEM.get(estudo, estudo))
        niveis.setdefault(categoria, set()).add(NIVEL[estudo])
    return fontes, niveis


def ranking(fontes, n=6):
    ordem = sorted(fontes, key=lambda c: (-len(fontes[c]), c))
    partes = []
    for categoria in ordem[:n]:
        partes.append(f"{categoria} ({len(fontes[categoria])})")
    return "; ".join(partes)


def main():
    mapeamento = ler(os.path.join(PASTA, "mapeamento.csv"))
    destinos = destinos_tipo_defeito(mapeamento)
    linhas_md = ["# Análises de sensibilidade", "", "Gerado por `sensibilidade.py`.", ""]

    # 1. Os 69% por tipo de correspondência.
    por_tipo = {}
    no_gang, total = proporcao_gang(destinos, lambda l: l["categoria_unificada"])
    for (estudo, _), linhas in destinos.items():
        if estudo in SEM_LINHAGEM:
            continue
        todos = True
        for linha in linhas:
            if linha["categoria_unificada"] not in GANG_OF_EIGHT:
                todos = False
        if todos:
            tipo = linhas[0]["correspondencia"]
            por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
    linhas_md += ["## 1. Categorias acomodadas no Gang of Eight, por tipo de correspondência", "",
                  f"{no_gang} de {total} ({100 * no_gang / total:.0f}%) categorias de origem foram acomodadas nas oito categorias.", "",
                  "| Correspondência | Categorias | Parte das acomodadas |", "| --- | --- | --- |"]
    for tipo in ("Equivalente", "Mais restrita", "Mais ampla", "Parcial", "Nova"):
        n = por_tipo.get(tipo, 0)
        rotulo = tipo if tipo != "Nova" else "Nova (subcategoria criada na ampliação de Idempotency)"
        linhas_md.append(f"| {rotulo} | {n} | {100 * n / no_gang:.0f}% |")
    assert sum(por_tipo.values()) == no_gang

    # 2. Idempotency ampliada contra separada.
    no_gang_alt, total_alt = proporcao_gang(destinos, separar_estado)
    f_amp, n_amp = fontes_e_niveis(mapeamento, lambda l: l["categoria_unificada"])
    f_sep, n_sep = fontes_e_niveis(mapeamento, separar_estado)
    linhas_md += ["", "## 2. Idempotency ampliada contra Idempotency e State Reconciliation separadas", "",
                  "| Versão | Acomodadas no Gang of Eight | Categoria | Fontes | Níveis |", "| --- | --- | --- | --- | --- |",
                  f"| Ampliada | {no_gang} de {total} ({100 * no_gang / total:.0f}%) | Idempotency | {len(f_amp['Idempotency'])} | {len(n_amp['Idempotency'])} |",
                  f"| Separada | {no_gang_alt} de {total_alt} ({100 * no_gang_alt / total_alt:.0f}%) | Idempotency | {len(f_sep['Idempotency'])} | {len(n_sep['Idempotency'])} |",
                  f"| Separada | | State Reconciliation | {len(f_sep['State Reconciliation'])} | {len(n_sep['State Reconciliation'])} |"]

    # 3. QP3 com dois destinos.
    destinos_c03 = {}
    for linha in mapeamento:
        if linha["estudo_id"] == "C03" and linha["eixo"] == "Tipo de defeito":
            destinos_c03.setdefault(linha["categoria_origem"], []).append(linha["categoria_unificada"])
    consequencias = ler(os.path.join(EXTRACAO, "c03-consequencias.csv"))
    nomes = list(consequencias[0].keys())[1:]
    somas = {"primeiro": {}, "ambos": {}}
    for linha in consequencias:
        contagens = {}
        for nome in nomes:
            contagens[nome] = int(linha[nome])
        lista = destinos_c03[linha["categoria"]]
        alvos = {"primeiro": lista[:1], "ambos": lista}
        for modo, categorias in alvos.items():
            for categoria in categorias:
                acumulado = somas[modo].setdefault(categoria, {})
                for nome in nomes:
                    acumulado[nome] = acumulado.get(nome, 0) + contagens[nome]
    linhas_md += ["", "## 3. QP3: consequências no primeiro destino contra nos dois destinos", "",
                  "Só Data Fields (Configuration Data e Syntax) e Container Provisioning (Configuration Data e Service) têm dois destinos. Cada defeito tem uma única consequência no estudo original, e o total é 719.", "",
                  "| Categoria | Modo | Defeitos | Outage | Crash | Operação incorreta |", "| --- | --- | --- | --- | --- | --- |"]
    for categoria in ("Service", "Configuration Data", "Syntax", "Dependency", "Security"):
        for modo in ("primeiro", "ambos"):
            acumulado = somas[modo].get(categoria)
            if not acumulado:
                continue
            soma = sum(acumulado.values())
            linhas_md.append(
                f"| {categoria} | {modo} | {soma} | {100 * acumulado['Outage'] / soma:.0f}% | "
                f"{100 * acumulado['Crash'] / soma:.0f}% | {100 * acumulado['Incorrect Operations'] / soma:.0f}% |")

    # 4. Recorrência por grupo de pesquisa.
    for estudo in NIVEL:
        assert estudo in GRUPO, estudo
    grupos = {}
    for linha in mapeamento:
        if linha["eixo"] != "Tipo de defeito":
            continue
        grupos.setdefault(linha["categoria_unificada"], set()).add(GRUPO[LINHAGEM.get(linha["estudo_id"], linha["estudo_id"])])
    linhas_md += ["", "## 4. Recorrência por fonte e por grupo de pesquisa", "",
                  "| Categoria | Fontes | Grupos de pesquisa |", "| --- | --- | --- |"]
    for categoria in sorted(f_amp, key=lambda c: (-len(f_amp[c]), c)):
        linhas_md.append(f"| {categoria} | {len(f_amp[categoria])} | {len(grupos[categoria])} |")

    # 5. Subconjuntos do corpus.
    todos = set(NIVEL)
    kubernetes = set()
    for estudo, techs in TECNOLOGIA.items():
        if "Kubernetes" in techs:
            kubernetes.add(estudo)
    rahman = set()
    for estudo, grupo in GRUPO.items():
        if grupo == "Rahman":
            rahman.add(estudo)
    # Estudos com pontuação de qualidade 3 ou mais (sintese/qualidade.csv, gerado por qualidade.py).
    qualidade_alta = set()
    with open(os.path.join(PASTA, "qualidade.csv"), encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            if float(linha["total"]) >= 3:
                qualidade_alta.add(linha["estudo_id"])
    assert qualidade_alta <= todos, "ids da pontuação de qualidade fora do corpus"
    subconjuntos = [
        ("Corpus completo", todos),
        ("Sem estudos de Kubernetes", todos - kubernetes),
        ("Sem os sete estudos com A. Rahman entre os autores", todos - rahman),
        ("Sem a linhagem do Gang of Eight", todos - set(SEM_LINHAGEM)),
        ("Sem Nasiri et al. (2025)", todos - {NASIRI}),
        ("Sem os dois estudos baseados em documentação", todos - {NASIRI, SUN}),
        ("Pontuação de qualidade 3 ou mais", qualidade_alta),
    ]
    linhas_md += ["", "## 5. Categorias mais recorrentes em subconjuntos do corpus", "",
                  "| Subconjunto | Estudos | Seis categorias com mais fontes |", "| --- | --- | --- |"]
    for nome, estudos in subconjuntos:
        fontes, _ = fontes_e_niveis(mapeamento, lambda l: l["categoria_unificada"], estudos)
        linhas_md.append(f"| {nome} | {len(estudos)} | {ranking(fontes)} |")

    with open(os.path.join(PASTA, "sensibilidade.md"), "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(linhas_md) + "\n")
    print("\n".join(linhas_md))


if __name__ == "__main__":
    main()
