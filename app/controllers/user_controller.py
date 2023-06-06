from http import HTTPStatus
import json
import os
from typing import Any, Dict, Tuple
import bson

from pymongo import MongoClient
from app import config
from app.controllers.phone_controller import notify_new_user
from app.models import UserRequest, UserRequestSchema

from flask import abort, request

client = MongoClient(config.MONGO_URI)
db = client.get_database(config.MONGODB_NAME)
usersdb = db.get_collection("users")

def add_user() -> Tuple[dict, HTTPStatus]:
    request_data: Dict[str, Any] = request.json or {}
    user: UserRequest = UserRequestSchema().load(request_data)
    
    try:
        insert_result = usersdb.insert_one(user.__dict__)
    except Exception as e:
        return {"error": f"could not insert: {e}"}, HTTPStatus.INTERNAL_SERVER_ERROR

    notify_new_user(user)
    return {"user_id": f"{insert_result.inserted_id}"}, HTTPStatus.CREATED

def get_user(user_id: str) -> Tuple[dict, HTTPStatus]:
    user = usersdb.find_one({"_id": bson.ObjectId(user_id)})

    if not user:
        abort(404)
    return json.dumps(user, default=str), HTTPStatus.OK
