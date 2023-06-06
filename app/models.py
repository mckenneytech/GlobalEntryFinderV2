from datetime import datetime
from typing import List, Optional
from bson import ObjectId

from marshmallow import pre_load, pre_dump
from marshmallow_dataclass import class_schema, dataclass

from app.constants import SubscriptionType


@dataclass
class User:
    _id: str
    email: str
    phone_number: str
    locations: List[int]
    subsciption_type: Optional[SubscriptionType] = None
    no_later_than: Optional[datetime] = None
    last_notified_datetime: Optional[datetime] = None
    enabled: bool = True

    @pre_load
    def preload_data(self, data, **kwargs):
        if "_id" in data:
            data["_id"] = str(data["_id"])
        if "last_notified_datetime" in data and data['last_notified_datetime']:
            data["last_notified_datetime"] = data["last_notified_datetime"].strftime("%Y-%m-%d %H:%M:%S")
        if "no_later_than" in data and data['no_later_than']:
            data["no_later_than"] = data["no_later_than"].strftime("%Y-%m-%d %H:%M:%S")

        return data
    
    @pre_dump
    def process_data(self, data, **kwargs):
        if "_id" in data and isinstance(data["_id"], bytes) and len(data["_id"]) == 12 or len(data["_id"]) == 24:
            data["_id"] = ObjectId(data["_id"])
        if "last_notified_datetime" in data and data['last_notified_datetime']:
            data["last_notified_datetime"] = datetime.strptime(data["last_notified_datetime"], ("%Y-%m-%d %H:%M:%S"))
        if "no_later_than" in data and data['no_later_than']:
            data["no_later_than"] = datetime.strptime(data["no_later_than"], ("%Y-%m-%d %H:%M:%S"))
        return data

UserSchema = class_schema(User)


@dataclass
class UserRequest:
    email: str
    phone_number: str
    locations: List[int]
    subsciption_type: Optional[SubscriptionType] = None
    no_later_than: Optional[datetime] = None
    last_notified_datetime: Optional[datetime] = None
    enabled: bool = True

UserRequestSchema = class_schema(UserRequest)


@dataclass
class Location:
    _id: int
    name: str
    state: str
    last_known_appointment: datetime
    last_updated: datetime

LocationSchema = class_schema(Location)