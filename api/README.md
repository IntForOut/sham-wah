# Sham-Wah API

## Setup

Build virtual env

- with uv

```bash
uv sync
source .venv/bin/activate
```

- or with python venv

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## UV

```bash
uv run ./app/utils/generate_json.py
```

## Run

```bash
uv run fastapi dev
```

```bash
uvicorn app.main:app --reload --port 8000
```

```bash
fastapi dev
```
