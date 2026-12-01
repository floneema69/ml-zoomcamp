## Q1 : version de uv

`uv --version` renvoie : `uv 0.13.10 (x86_64-unknown-linux-gnu)`

## Q2 : version de scikit-learn

**Réponse : `1.7.2`**

Elle est fixée dans `pyproject.toml` (`"scikit-learn==1.7.2"`) et dans `uv.lock`. L'environnement doit être installé avec `uv sync --locked`, sans régénérer le fichier de verrouillage.

## Q3 : probabilité de conversion (modèle chargé avec pickle)

**Réponse : `0.533`**

Script `q3.py` : vérifie le SHA-256 de `pipeline.bin` (`1646bbdc…f629f1`, conforme), le charge avec `pickle` et appelle `predict_proba` sur le lead `paid_ads` / `technology` / `employed` / `north_america`. Probabilité brute : `0.532994`.

Lancement : `uv run python q3.py`

## Q4 : probabilité du deuxième client (API)

**Réponse : 0.770**

L'API est lancée avec `uv run uvicorn predict:app --host 0.0.0.0 --port 9696`. Une requête `POST /predict` avec le client de l'énoncé (`organic_search`, `europe`, `lead_score` 0.74) renvoie :

`{"conversion_probability":0.769799,"conversion":true}`

La probabilité de conversion est de 0.770 arrondie à 3 décimales, et le modèle prédit que ce client va s'inscrire.

## Q5 : image de base du Dockerfile

**Réponse : `python:3.11.15-slim-bookworm`**

C'est l'image déclarée sur la ligne `FROM` du `Dockerfile`, fixée par son empreinte `sha256`. Elle contient Python 3.11.15 sur une Debian Bookworm allégée.

## Q6 : probabilité avec le conteneur

**Réponse : 0.770**

L'image est construite avec `docker build -t zoomcamp-model:2026-hw5 .`, puis lancée avec `docker run --rm -p 9696:9696 zoomcamp-model:2026-hw5`.

- `python q6_test.py` renvoie `{'conversion_probability': 0.769799, 'conversion': True}`, soit 0.770 arrondie à 3 décimales, comme à la question 4.
- `curl -s http://localhost:9696/health` renvoie `{"status":"ok", ...}`, avec l'empreinte du modèle `1646bbdc...`, identique à celle de `model_metadata.json`.
