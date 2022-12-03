import requests
from apscheduler.schedulers.blocking import BlockingScheduler
from pymongo import MongoClient
from dateutil import parser

from app import config
from app.controllers.phone_controller import notify_appt_available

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

    for user in cursor:
        if not user['enabled']:
            continue
        for location_id in user['locations']:
            r = requests.request(method="GET", url=f"{config.HOST}/v2/locations/{location_id}").json()
            if len(r["appointments"]) > 0 and r["appointments"][0]["last_known_appointment"]:
                new_appt = parser.parse(r["appointments"][0]["last_known_appointment"], ignoretz=True)
                no_later_than = user.get('no_later_than')
                print(f"Checking for appointments no later than {no_later_than}")
                if not no_later_than or new_appt <= no_later_than:
                    message_sid = notify_appt_available(
                        user['phone_number'], 
                        r['appointments'][0]['name'], 
                        r['appointments'][0]['last_known_appointment'].rstrip(" GMT")
                    )
                    print(f"Sent text: {message_sid}")
            print(f"Done checking")

sched.start()
