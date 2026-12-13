import os
from flask import Flask
from app.models import init_db
from app.routes import main


def create_app(test_config=None):
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "student-management-secret"
    )

    app.config["DATABASE"] = os.environ.get(
        "DATABASE_PATH",
        "students.db"
    )

    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])
    app.register_blueprint(main)

    return app