FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# 1) Dependências primeiro: o Docker reaproveita essa camada enquanto
#    o requirements.txt não mudar (builds seguintes ficam bem mais rápidos).
COPY requirements.txt .
RUN pip install -r requirements.txt

# 2) Código do projeto (o .dockerignore deixa de fora .env, .venv, *.db etc.)
COPY . .

# 3) Usuário sem privilégios + pasta para dados persistentes (checkpoints.db)
RUN useradd --create-home appuser \
    && mkdir -p /data \
    && chown -R appuser:appuser /app /data
USER appuser

# O caminho do banco da memória vem de variável de ambiente.
# Monte um volume em /data na hospedagem para a memória sobreviver a redeploys.
ENV CHECKPOINT_DB=/data/checkpoints.db

# Ajuste para o nome do seu arquivo de entrada (o que contém o AsyncTeleBot).
CMD ["python", "app.py"]
