from datetime import datetime, timedelta, timezone, tzinfo
from http import HTTPStatus
from typing import Tuple
from dateutil import parser

from pymongo import MongoClient
from app import config
from app.models import Location, LocationSchema
import requests

client = MongoClient(config.MONGO_URI)
db = client.get_database(config.MONGODB_NAME)
locationsdb = db.get_collection("locations")

def get_all_locations() -> Tuple[dict, HTTPStatus]:
    r: requests.Response = requests.request(method="GET", url="https://ttp.cbp.dhs.gov/schedulerapi/locations/?temporary=false&inviteOnly=false&operational=true&serviceName=Global Entry")

    if r.status_code != HTTPStatus.OK:
        return r.json(), r.status_code

    locations = []
    for raw_location in r.json():
        location: Location = Location(
            raw_location["id"],
            raw_location["name"],
            raw_location["state"],
            None,
            None,
        )
        locations.append(location)
        if not locationsdb.find_one({"id": raw_location['id']}):
            try:
                insert_one_result = locationsdb.insert_one(location.__dict__)
            except Exception as e:
                return {"error": f"could not insert: {e}"}, HTTPStatus.INTERNAL_SERVER_ERROR


    return {"locations":LocationSchema().dump(
        locations, many=True
    )}, HTTPStatus.OK

def get_location(location_id: str) -> Tuple[dict[str, list], HTTPStatus]:
    location = locationsdb.find_one({"_id": int(location_id)})
    appointment_list = {"appointments": []}
    if not location['last_updated'] or location['last_updated'].replace(tzinfo=timezone.utc) < datetime.now(timezone.utc) - timedelta(minutes=10):
        r = requests.request(
            method="GET", 
            url=f"https://ttp.cbp.dhs.gov/schedulerapi/slots?orderBy=soonest&limit=1&locationId={location_id}&minimum=1"
        ).json()

        location['last_updated'] = datetime.now(timezone.utc)
        if len(r) > 0:
            for i in r:
                location['last_known_appointment'] = parser.parse(i["startTimestamp"])
                location['last_updated'] = datetime.utcnow()
                appointment_list["appointments"].append(location)
        else:
            location['last_known_appointment'] = None

        try:
            insert_one_result = locationsdb.update_one({"_id": int(location_id)}, {"$set": location}, upsert=True)
        except Exception as e:
            return {"error": f"could not insert: {e}"}, HTTPStatus.INTERNAL_SERVER_ERROR
    else:
        appointment_list["appointments"].append(location)


    return appointment_list, HTTPStatus.OK