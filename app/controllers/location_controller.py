from http import HTTPStatus
from typing import List, Tuple
from app.models import Location, LocationSchema

def get_locations() -> Tuple[dict, HTTPStatus]:
    print("getting locations")
    location = Location(0, "test", "TX")
    location2 = Location(0, "test", "TX")
    return {"locations":LocationSchema().dump(
        [location, location2], many=True
    )}, HTTPStatus.OK