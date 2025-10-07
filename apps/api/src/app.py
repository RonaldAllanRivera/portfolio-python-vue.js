import os
from flask import Flask, jsonify
from flask_cors import CORS


def create_app() -> Flask:
    app = Flask(__name__)

    # Basic config
    app.config["ENV"] = os.getenv("ENV", "development")
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET", "change_me")

    # CORS
    origins = os.getenv("CORS_ORIGINS", "").split(",")
    CORS(
        app,
        resources={r"/api/*": {"origins": origins}},
        supports_credentials=True,
    )

    @app.get("/healthz")
    def health_root():
        return jsonify({"status": "ok"})

    @app.get("/api/v1/health")
    def health_v1():
        return jsonify({"status": "ok", "version": "v1"})

    return app


if __name__ == "__main__":
    app = create_app()
    # Require API_HOST and API_PORT to be provided via environment (.env)
    host = os.environ["API_HOST"]
    port = int(os.environ["API_PORT"])
    app.run(host=host, port=port)
