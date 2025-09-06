from flask import Flask
from src.routes.file_route import file_bp


def create_app(config_class="config.Config"):
    PREFIX = "api"
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.register_blueprint(file_bp, url_prefix=f"/{PREFIX}")

    return app
