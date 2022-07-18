from datetime import time
from typing import List
from marshmallow_dataclass import class_schema, dataclass

from app.constants import SubscriptionType

@dataclass
class User:
    id: int
    email: str
    phone: str
    locations: List[int]
    subsciption_type: SubscriptionType

UserSchema = class_schema(User)

@dataclass
class Location:
    id: int
    name: str
    state: str

LocationSchema = class_schema(Location)