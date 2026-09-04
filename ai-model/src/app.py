from flask import Flask

from .api.recommendation import recommendation_blueprint
from .services.model_loader import load_recommendation_artifact


def create_app():
    app = Flask(__name__)
    model = load_recommendation_artifact()
    app.config["RECOMMENDATION_MODEL"] = model
    app.register_blueprint(recommendation_blueprint)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
