from http import HTTPStatus
from typing import Tuple
from app.constants import SubscriptionType
from app.models import User, UserSchema

def add_user() -> Tuple[str, HTTPStatus]:
    print("adding user")
    return "", HTTPStatus.CREATED

def get_user(user_id: str) -> Tuple[User, HTTPStatus]:
    print("getting user")
    user = User(int(user_id), "", "", [], SubscriptionType.LIFETIME)
    return {"user": UserSchema().dump(user)}, HTTPStatus.OK