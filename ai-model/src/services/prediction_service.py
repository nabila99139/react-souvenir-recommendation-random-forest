import pandas as pd


class PredictionInputError(ValueError):
    """Raised when a prediction request does not match the trained model input."""


# Mapping dari field name yang dikirim frontend/n8n → nama kolom model (dari Google Form)
FIELD_MAPPING = {
    "jenis_kelamin": "Jenis Kelamin",
    "usia": "Berapa usia Anda saat ini?",
    "penerima": "Siapa orang yang paling Anda harapkan untuk memberikan oleh-oleh kepada Anda?",
    "aktivitas": "Apa aktifitas utama Anda saat ini?",
    "budget": "Menurut Anda berapa budget oleh-oleh yang pantas/sopan/layak untuk diberikan kepada Anda",
    "kesan": "Anda paling mengharapkan kesan seperti apa dari oleh-oleh tersebut?",
}


def predict_category(preferences, model):
    missing_fields = [field for field in FIELD_MAPPING if field not in preferences]
    if missing_fields:
        raise PredictionInputError(
            f"Field wajib belum dikirim: {', '.join(missing_fields)}."
        )

    row = {}
    for frontend_key, model_key in FIELD_MAPPING.items():
        value = preferences[frontend_key]
        if value in (None, ""):
            raise PredictionInputError(f"Field '{frontend_key}' wajib diisi.")
        row[model_key] = value

    df = pd.DataFrame([row])
    prediction = model.predict(df)
    return prediction[0]
