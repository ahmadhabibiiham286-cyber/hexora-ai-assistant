# Cara Instalasi

## Instalasi Lokal

Persyaratan utama adalah Python 3.10 atau lebih baru.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## Windows

```bat
py -3.10 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

## Instalasi Paket

```bash
python -m pip install -e .
hexora --help
```

## Docker

```bash
docker compose up --build
```
