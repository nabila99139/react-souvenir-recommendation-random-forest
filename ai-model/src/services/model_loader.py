from pathlib import Path

import joblib

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "model_rekomendasi_oleh_oleh.pkl"


def load_recommendation_artifact():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"File model tidak ditemukan: {MODEL_PATH}")

    artifact = joblib.load(MODEL_PATH)

    if not isinstance(artifact, object) or not hasattr(artifact, "predict"):
        raise ValueError("Artefak model harus berupa sklearn Pipeline yang memiliki method predict().")

    return artifact
