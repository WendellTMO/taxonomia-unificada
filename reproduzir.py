"""Refaz as análises do artigo e confere os números principais.

Uso, na pasta do pacote:
    python3 reproduzir.py
No Windows: py reproduzir.py
Requisito: Python 3.9 ou mais recente, sem pacotes externos.
"""
import csv
import os
import subprocess
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))

# (script, o que ele refaz, arquivo onde a saída fica guardada ou None)
SCRIPTS = [
    ("sintese/sintese.py", "taxonomia unificada e matrizes", None),
    ("sintese/qualidade.py", "pontuação de qualidade dos estudos", None),
    ("sintese/sensibilidade.py", "análises de sensibilidade", None),
    ("figuras/gerar_linhas_figuras.py", "dados das Figuras 2, 4 e 5", "figuras/dados-das-figuras.txt"),
]


def executar(script):
    # UTF-8 forçado para os acentos não quebrarem a saída no Windows.
    ambiente = dict(os.environ, PYTHONIOENCODING="utf-8")
    resultado = subprocess.run(
        [sys.executable, os.path.join(PASTA, script)],
        cwd=PASTA, capture_output=True, text=True, encoding="utf-8", env=ambiente,
    )
    if resultado.returncode != 0:
        print(resultado.stderr)
        sys.exit(f"O script {script} falhou.")
    return resultado.stdout


def contar_linhas(caminho):
    with open(os.path.join(PASTA, caminho), encoding="utf-8") as arquivo:
        return len(list(csv.DictReader(arquivo)))


def main():
    saidas = ""
    for script, descricao, arquivo_saida in SCRIPTS:
        print(f"Executando {script} ({descricao})")
        saida = executar(script)
        saidas += saida
        if arquivo_saida:
            with open(os.path.join(PASTA, arquivo_saida), "w", encoding="utf-8") as arquivo:
                arquivo.write(saida)

    with open(os.path.join(PASTA, "sintese", "sensibilidade.md"), encoding="utf-8") as arquivo:
        sensibilidade = arquivo.read()

    # Cada número do artigo e o teste que o confirma.
    conferencias = [
        ("20 estudos no corpus", contar_linhas("extracao/extracao-estudos.csv") == 20),
        ("160 registros de categoria", contar_linhas("extracao/extracao-categorias.csv") == 160),
        ("129 de tipo de defeito, 20 de efeito e 11 de outra dimensão",
         "'Tipo de defeito': 129" in saidas and "'Efeito': 20" in saidas and "'Outra dimensão': 11" in saidas),
        ("19 categorias unificadas: 8 do Gang of Eight e 11 novas",
         "19 categorias unificadas: 8 do Gang of Eight e 11 novas" in saidas),
        ("78 de 113 categorias (69%) acomodadas no Gang of Eight", "78 de 113 (69%)" in sensibilidade),
        ("67 de 113 (59%) sem a ampliação de Idempotency", "67 de 113 (59%)" in sensibilidade),
        ("Service com 42% de indisponibilidade quando conta os dois destinos",
         "| Service | ambos | 96 | 42% |" in sensibilidade),
    ]

    print()
    print("Números do artigo:")
    falhas = 0
    for descricao, confere in conferencias:
        if confere:
            print(f"  OK      {descricao}")
        else:
            print(f"  FALHOU  {descricao}")
            falhas += 1
    if falhas:
        sys.exit(f"{falhas} número(s) não conferem com o artigo.")
    print()
    print("Tudo confere com o artigo. Os resultados estão em sintese/ e figuras/.")


if __name__ == "__main__":
    main()
