from apscheduler.schedulers.blocking import BlockingScheduler
from pymongo import MongoClient
import requests
from app import config

client = MongoClient(config.MONGO_URI)
db = client.get_database(config.MONGODB_NAME)
usersdb = db.get_collection("users")
locationsdb = db.get_collection("locations")

sched = BlockingScheduler()

@sched.scheduled_job('interval', minutes=10)
def check_for_new_appointments():
    print("Starting job to check for new appointments")
    cursor = usersdb.find({})

    for user in cursor:
        for location_id in user['locations']:
            r = requests.request(method="GET", url=f"{config.HOST}/v2/locations/{location_id}").json()
            if len(r["appointments"]) > 0 and r["appointments"][0]["last_known_appointment"]:
                print(f"Notifying {user['phone_number']} that appointment is available at {r['appointments'][0]['name']} on {r['appointments'][0]['last_known_appointment']}")

sched.start()
