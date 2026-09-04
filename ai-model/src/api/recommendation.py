from flask import Blueprint, current_app, jsonify, request

from ..services.prediction_service import PredictionInputError, predict_category

recommendation_blueprint = Blueprint("recommendation", __name__)


@recommendation_blueprint.post("/predict")
def predict():
    preferences = request.get_json(silent=True)

    if preferences is None:
        return jsonify({"success": False, "message": "Request body harus berupa JSON."}), 400

    try:
        category = predict_category(
            preferences=preferences,
            model=current_app.config["RECOMMENDATION_MODEL"],
        )
    except PredictionInputError as error:
        return jsonify({"success": False, "message": str(error)}), 400
    except Exception as error:
        return jsonify({"success": False, "message": "Terjadi kesalahan internal."}), 500

    return jsonify({"success": True, "kategori": category})
