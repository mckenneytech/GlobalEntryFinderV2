from flask import Blueprint
from app.controllers import user_controller, location_controller

user_routes = Blueprint("user", __name__)
user_routes.route("/", methods=["POST"])(user_controller.add_user)
user_routes.route("/<user_id>", methods=["GET"])(user_controller.get_user)

location_routes = Blueprint("locations", __name__)
location_routes.route("/", methods=["GET"])(location_controller.get_all_locations)
location_routes.route("/<location_id>", methods=["GET"])(location_controller.get_location)