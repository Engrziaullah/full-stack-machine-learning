# FastAPI Complete Guide

## 🔍 Overview

FastAPI fundamentals followed by a complete applied project: training a
model, serving it behind a FastAPI backend, and calling it from a small
Streamlit frontend.

## 📚 Contents

| File | Covers |
|---|---|
| `main.py` | Basic FastAPI app: routes, JSON responses, Pydantic models |
| `test .py` | Running the app with `uvicorn` |
| `patients.json` | Sample request/response data for the basic app |

### `ML + FastAPI project/`

An end-to-end applied project:

| File | Covers |
|---|---|
| `fastapi_ml_model.ipynb` | Trains a classifier (`RandomForestClassifier` via an sklearn `Pipeline`/`ColumnTransformer`) on `insurance.csv` and saves it to `model.pkl` |
| `main.py` / `app.py` | Serves `model.pkl` behind a FastAPI endpoint |
| `frontend.py` | Streamlit frontend that calls the API |
| `insurance.csv`, `patients.json` | Data used to train/query the model |

## Prerequisites

`fastapi`, `uvicorn`, `pydantic`, `scikit-learn`, `pandas`, `streamlit`, `requests`
