"""Monta a taxonomia unificada e as matrizes a partir do mapeamento.

Uso: python3 sintese.py
Lê ../extracao/extracao-categorias.csv, ../extracao/extracao-estudos.csv,
../extracao/c03-consequencias.csv e mapeamento.csv. Gera nesta pasta:
- taxonomia-unificada.csv: uma linha por categoria unificada
- matriz-categoria-tecnologia.csv e matriz-categoria-nivel.csv: número de estudos
- matriz-categoria-consequencia.csv: consequências do Zhang et al. 2026 (TSE) somadas por categoria unificada
e imprime os números da seção "O que vira resultado" de regras-mapeamento.md.
"""
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))
EXTRACAO = os.path.join(PASTA, "..", "extracao")

GANG_OF_EIGHT = ["Conditional", "Configuration Data", "Dependency", "Documentation",
                 "Idempotency", "Security", "Service", "Syntax"]

# Nível principal de cada estudo (proposta: script, orquestrador, reconciliação, teste, LLM; Drosos pede ecossistema).
NIVEL = {
    "C01": "Script", "C02": "Script", "C03": "Script", "C04": "Ecossistema", "C05": "Script",
    "C06": "Reconciliação de estado", "C07": "Script", "C08": "Código gerado por LLM",
    "C09": "Código gerado por LLM", "C10": "Script", "C11": "Teste",
    "S009": "Orquestrador", "S014": "Script", "S085": "Script", "S134": "Orquestrador",
    "W4402442668": "Orquestrador", "W4415035879": "Código gerado por LLM", "W4412129645": "Script",
    "W7125925649": "Orquestrador", "W4368408077": "Orquestrador",
}
NIVEIS = ["Script", "Teste", "Ecossistema", "Reconciliação de estado", "Orquestrador", "Código gerado por LLM"]

# Tecnologias de cada estudo.
TECNOLOGIA = {
    "C01": ["Puppet"], "C02": ["PL-IaC", "Terraform"], "C03": ["Kubernetes"], "C04": ["Ansible", "Puppet", "Chef"],
    "C05": ["Terraform"], "C06": ["Ansible"], "C07": ["Ansible"], "C08": ["Terraform"],
    "C09": ["CloudFormation"], "C10": ["Kubernetes"], "C11": ["Ansible"],
    "S009": ["Kubernetes"], "S014": ["Ansible"], "S085": ["Kubernetes"], "S134": ["Kubernetes"],
    "W4402442668": ["Kubernetes"], "W4415035879": ["Ansible"], "W4412129645": ["Kubernetes"],
    "W7125925649": ["Kubernetes"], "W4368408077": ["Kubernetes"],
}
TECNOLOGIAS = ["Puppet", "Chef", "Ansible", "Terraform", "PL-IaC", "CloudFormation", "Kubernetes"]

# R2: a replicação usa as categorias do Gang of Eight por desenho; as duas contam como uma fonte (linhagem).
LINHAGEM = {"C02": "C01"}


def ler(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


def escrever(nome, colunas, linhas):
    with open(os.path.join(PASTA, nome), "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(colunas)
        for linha in linhas:
            escritor.writerow(linha)


def main():
    categorias = ler(os.path.join(EXTRACAO, "extracao-categorias.csv"))
    mapeamento = ler(os.path.join(PASTA, "mapeamento.csv"))

    # Toda categoria extraída precisa aparecer no mapeamento, e vice-versa.
    # Uma categoria de origem pode ter mais de um destino (uma linha por destino).
    chaves_extracao = set()
    for linha in categorias:
        chaves_extracao.add((linha["estudo_id"], linha["categoria"]))
    chaves_mapa = set()
    destinos_vistos = set()
    for linha in mapeamento:
        chave = (linha["estudo_id"], linha["categoria_origem"])
        destino = chave + (linha["categoria_unificada"],)
        assert destino not in destinos_vistos, f"destino repetido no mapeamento: {destino}"
        destinos_vistos.add(destino)
        chaves_mapa.add(chave)
    assert chaves_extracao == chaves_mapa, (chaves_extracao - chaves_mapa, chaves_mapa - chaves_extracao)
    for linha in mapeamento:
        assert linha["estudo_id"] in NIVEL, linha["estudo_id"]

    # Regra das subcategorias: se uma categoria unificada tem subcategorias, todo destino nela cai em pelo menos uma.
    tem_subcategoria = set()
    for linha in mapeamento:
        if linha["subcategoria_unificada"]:
            tem_subcategoria.add(linha["categoria_unificada"])
    for linha in mapeamento:
        if linha["eixo"] == "Tipo de defeito" and linha["categoria_unificada"] in tem_subcategoria:
            assert linha["subcategoria_unificada"], f"sem subcategoria: {linha['estudo_id']} {linha['categoria_origem']}"

    # Regra 6: quanto coube no Gang of Eight, contando cada categoria de origem uma vez.
    # Ela coube se todos os seus destinos são do Gang of Eight. C01 e C02 ficam de fora porque são a própria base.
    por_eixo = {}
    destinos_por_origem = {}
    for linha in mapeamento:
        chave = (linha["estudo_id"], linha["categoria_origem"])
        if chave not in destinos_por_origem:
            por_eixo[linha["eixo"]] = por_eixo.get(linha["eixo"], 0) + 1
            destinos_por_origem[chave] = []
        if linha["eixo"] == "Tipo de defeito":
            destinos_por_origem[chave].append(linha["categoria_unificada"])
    no_gang = 0
    em_nova = 0
    for (estudo, _), destinos in destinos_por_origem.items():
        if not destinos or estudo in ("C01", "C02"):
            continue
        todos_no_gang = True
        for destino in destinos:
            if destino not in GANG_OF_EIGHT:
                todos_no_gang = False
        if todos_no_gang:
            no_gang += 1
        else:
            em_nova += 1
    total = no_gang + em_nova
    print("Categorias por eixo:", por_eixo)
    print(f"Tipo de defeito fora C01 e C02: {total}; no Gang of Eight {no_gang} ({100 * no_gang / total:.0f}%); "
          f"em categoria nova {em_nova} ({100 * em_nova / total:.0f}%)")

    # Taxonomia unificada.
    estudos_por_categoria = {}
    subcategorias = {}
    correspondencias = {}
    for linha in mapeamento:
        if linha["eixo"] != "Tipo de defeito":
            continue
        categoria = linha["categoria_unificada"]
        estudos_por_categoria.setdefault(categoria, set()).add(linha["estudo_id"])
        for sub in linha["subcategoria_unificada"].split("; "):
            if sub:
                subcategorias.setdefault(categoria, set()).add(sub)
        correspondencias.setdefault(categoria, []).append(linha["correspondencia"])

    ordem = []
    for categoria in GANG_OF_EIGHT:
        ordem.append(categoria)
    novas = []
    for categoria in estudos_por_categoria:
        if categoria not in GANG_OF_EIGHT:
            novas.append(categoria)
    fontes_por_categoria = {}
    for categoria, estudos in estudos_por_categoria.items():
        fontes = set()
        for estudo in estudos:
            fontes.add(LINHAGEM.get(estudo, estudo))
        fontes_por_categoria[categoria] = fontes
    novas.sort(key=lambda nome: (-len(fontes_por_categoria[nome]), nome))
    for categoria in novas:
        ordem.append(categoria)

    linhas_taxonomia = []
    for categoria in ordem:
        estudos = sorted(estudos_por_categoria[categoria])
        niveis = set()
        for estudo in estudos:
            niveis.add(NIVEL[estudo])
        origem = "Gang of Eight" if categoria in GANG_OF_EIGHT else "Nova"
        num_fontes = len(fontes_por_categoria[categoria])
        situacao = "Específica" if num_fontes == 1 else "Compartilhada"
        linhas_taxonomia.append([
            categoria, origem, situacao, num_fontes, len(estudos), len(niveis),
            "; ".join(sorted(subcategorias.get(categoria, set()))),
            "; ".join(estudos), "; ".join(n for n in NIVEIS if n in niveis),
        ])
    escrever("taxonomia-unificada.csv",
             ["categoria", "origem", "situacao", "num_fontes", "num_estudos", "num_niveis", "subcategorias", "estudos", "niveis"],
             linhas_taxonomia)

    # Matrizes por nível e por tecnologia (número de estudos).
    linhas_nivel = []
    linhas_tecnologia = []
    for categoria in ordem:
        estudos = estudos_por_categoria[categoria]
        contagem_nivel = []
        for nivel in NIVEIS:
            n = 0
            for estudo in estudos:
                if NIVEL[estudo] == nivel:
                    n += 1
            contagem_nivel.append(n)
        linhas_nivel.append([categoria] + contagem_nivel)
        contagem_tecnologia = []
        for tecnologia in TECNOLOGIAS:
            n = 0
            for estudo in estudos:
                if tecnologia in TECNOLOGIA[estudo]:
                    n += 1
            contagem_tecnologia.append(n)
        linhas_tecnologia.append([categoria] + contagem_tecnologia)
    escrever("matriz-categoria-nivel.csv", ["categoria"] + NIVEIS, linhas_nivel)
    escrever("matriz-categoria-tecnologia.csv", ["categoria"] + TECNOLOGIAS, linhas_tecnologia)

    # Consequências do C03 somadas por categoria unificada.
    # shortcut: com dois destinos, as consequências vão só para o primeiro (o estudo não as divide por subcategoria).
    destino_c03 = {}
    for linha in mapeamento:
        if linha["estudo_id"] == "C03" and linha["categoria_origem"] not in destino_c03:
            destino_c03[linha["categoria_origem"]] = linha["categoria_unificada"]
    consequencias = ler(os.path.join(EXTRACAO, "c03-consequencias.csv"))
    nomes = list(consequencias[0].keys())[1:]
    somas = {}
    for linha in consequencias:
        unificada = destino_c03[linha["categoria"]]
        if unificada not in somas:
            somas[unificada] = [0] * len(nomes)
        for indice in range(len(nomes)):
            somas[unificada][indice] += int(linha[nomes[indice]])
    linhas_consequencia = []
    for categoria in ordem:
        if categoria in somas:
            linhas_consequencia.append([categoria] + somas[categoria])
    escrever("matriz-categoria-consequencia.csv", ["categoria"] + nomes, linhas_consequencia)

    print(f"{len(ordem)} categorias unificadas: {len(GANG_OF_EIGHT)} do Gang of Eight e {len(novas)} novas")
    for linha in linhas_taxonomia:
        print(f"  {linha[0]:32} {linha[1]:14} {linha[2]:13} fontes={linha[3]:2} estudos={linha[4]:2} níveis={linha[5]}")


if __name__ == "__main__":
    main()
