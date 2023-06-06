from datetime import datetime
import requests
from apscheduler.schedulers.blocking import BlockingScheduler
from bson import ObjectId
from pymongo import MongoClient
from dateutil import parser

from app import config
from app.controllers.phone_controller import notify_appt_available
from app.models import User, UserSchema

client = MongoClient(config.MONGO_URI)
db = client.get_database(config.MONGODB_NAME)
usersdb = db.get_collection("users")
locationsdb = db.get_collection("locations")

sched = BlockingScheduler()

clock_interval = config.CLOCK_INTERVAL_IN_MINUTES


@sched.scheduled_job('interval', minutes=clock_interval)
def check_for_new_appointments():
    print("Starting job to check for new appointments")
    cursor = usersdb.find({})

    for c in cursor:
        user: User = UserSchema().load(c)
        if not user.enabled:
            continue
        if user.last_notified_datetime:
            time_since_last_notification = datetime.now() - user.last_notified_datetime
            if time_since_last_notification.total_seconds() < config.NOTIFICATION_COOLDOWN_IN_MINUTES * 60:
                print(f"Skipping {user.phone_number} because they were notified too recently")
                continue
        for location_id in user.locations:
            r = requests.request(method="GET", url=f"{config.HOST}/v2/locations/{location_id}").json()
            if len(r["appointments"]) > 0 and r["appointments"][0]["last_known_appointment"]:
                new_appt = parser.parse(r["appointments"][0]["last_known_appointment"], ignoretz=True)
                no_later_than = user.no_later_than
                print(f"Checking for appointments no later than {no_later_than}")
                if not no_later_than or new_appt <= no_later_than:
                    message_sid = notify_appt_available(
                        user.phone_number, 
                        r['appointments'][0]['name'], 
                        r['appointments'][0]['last_known_appointment'].rstrip(" GMT")
                    )
                    user.last_notified_datetime = datetime.now()
                    usersdb.update_one({"_id": ObjectId(user._id)}, {"$set": {"last_notified_datetime": user.last_notified_datetime}})
                    print(f"Sent text: {message_sid}")
            print(f"Done checking")

sched.start()
