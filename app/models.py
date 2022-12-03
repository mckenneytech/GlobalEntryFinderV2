from datetime import datetime
from typing import List, Optional
from marshmallow_dataclass import class_schema, dataclass

from app.constants import SubscriptionType

@dataclass
class User:
    email: str
    phone_number: str
    locations: List[int]
    subsciption_type: Optional[SubscriptionType] = None
    no_later_than: Optional[datetime] = None
    enabled: bool = True

UserSchema = class_schema(User)

@dataclass
class Location:
    _id: int
    name: str
    state: str
    last_known_appointment: datetime
    last_updated: datetime

LocationSchema = class_schema(Location)