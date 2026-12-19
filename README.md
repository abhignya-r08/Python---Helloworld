# Python Hello World

A simple Flask web application for learning Azure DevOps pipelines.

## Requirements
Python 3.12 or newer

## Install dependencies
```bash
python -m pip install -r requirements.txt
```

## Run locally
```bash
python app.py
```
Open http://127.0.0.1:8000

## Run tests
```bash
pytest
```

## Production start command
```bash
gunicorn --bind 0.0.0.0:${PORT:-8000} app:app
```
