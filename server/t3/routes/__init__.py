# your_api/routes/__init__.py
from flask import Blueprint

from t3.routes import users


def register_blueprints(app):
    app.register_blueprint(users.bp)

    # later:
    # from your_api.routes import plates
    # app.register_blueprint(plates.bp)
