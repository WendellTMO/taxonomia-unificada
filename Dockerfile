# Ambiente fixo para refazer as análises do artigo.
# Uso, na pasta do pacote:
#   docker build -t taxonomia .
#   docker run --rm taxonomia
# Python 3.14.4 fixado por digest: a mesma imagem em qualquer máquina, Intel ou ARM.
FROM python:3.14.4-slim@sha256:2ca02f32b4d9d893863367ce07ec1972819f476dd38d8612f2a9cb6a41cbb727

WORKDIR /pacote
COPY . .

CMD ["python3", "reproduzir.py"]
