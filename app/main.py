from flask import Flask
import app.routes as routes

def create_app() -> Flask:
    """Bootstrap Flask app."""
    flask_app = Flask(__name__)
    flask_app.config.from_object("app.config")

    flask_app.register_blueprint(routes.user_routes, url_prefix="/v2/user")
    flask_app.register_blueprint(routes.location_routes, url_prefix="/v2/locations")

    return flask_app

app = create_app()