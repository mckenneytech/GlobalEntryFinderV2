from http import HTTPStatus
import os
from typing import Any, Dict, Tuple
import bson

from pymongo import MongoClient
from app import config
from app.constants import SubscriptionType
from app.models import User, UserSchema

from flask import request

client = MongoClient(config.MONGO_URI)
db = client.get_database(config.MONGODB_NAME)
usersdb = db.get_collection("users")

def add_user() -> Tuple[str, HTTPStatus]:
    request_data: Dict[str, Any] = request.json or {}
    user: User = UserSchema().load(request_data)
    
    try:
        insert_result = usersdb.insert_one(user.__dict__)
    except Exception as e:
        return {"error": f"could not insert: {e}"}, HTTPStatus.INTERNAL_SERVER_ERROR
    
    return f"{insert_result.inserted_id}", HTTPStatus.CREATED

def get_user(user_id: str) -> Tuple[User, HTTPStatus]:
    print("getting user")
    user = User(int(user_id), "", "", [], SubscriptionType.LIFETIME)
    return {"user": UserSchema().dump(user)}, HTTPStatus.OK