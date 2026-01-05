
from flask import Flask

from t3.extensions import db
from t3.routes import register_blueprints


def create_app(config_object="config.DevConfig"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # init extensions
    db.init_app(app)

    # register blueprints
    register_blueprints(app)

    # simple health route
    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    # create tables on startup (for dev)
    with app.app_context():
        db.create_all()

    return app
