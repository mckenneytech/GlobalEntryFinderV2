from datetime import datetime, timezone
import requests
from apscheduler.schedulers.blocking import BlockingScheduler
from pymongo import MongoClient
from twilio.rest import Client
from dateutil import tz, parser

from app import config

client = MongoClient(config.MONGO_URI)
db = client.get_database(config.MONGODB_NAME)
usersdb = db.get_collection("users")
locationsdb = db.get_collection("locations")

sched = BlockingScheduler()

account_sid = config.TWILIO_ACCOUNT_SID
auth_token = config.TWILIO_AUTH_TOKEN
client = Client(account_sid, auth_token)

clock_interval = config.CLOCK_INTERVAL_IN_MINUTES

def notify_by_phone(
    phone_number: str,
    location_name: str,
    appt_time: str,
):
    print(f"Notifying {phone_number} that appointment is available at {location_name} on {appt_time}")
    message = client.messages.create(
         body=f'Appt available at {location_name} on {appt_time}',
         from_=config.TWILIO_PHONE_NUMBER,
         to=f'+1{phone_number}'
     )
    return message.sid


@sched.scheduled_job('interval', minutes=clock_interval)
def check_for_new_appointments():
    print("Starting job to check for new appointments")
    cursor = usersdb.find({})

    for user in cursor:
        for location_id in user['locations']:
            r = requests.request(method="GET", url=f"{config.HOST}/v2/locations/{location_id}").json()
            if len(r["appointments"]) > 0 and r["appointments"][0]["last_known_appointment"]:
                new_appt = parser.parse(r["appointments"][0]["last_known_appointment"], ignoretz=True)
                no_later_than = user.get('no_later_than')
                print(f"Checking for appointments no later than {no_later_than}")
                if not no_later_than or new_appt <= no_later_than:
                    message_sid = notify_by_phone(
                        user['phone_number'], 
                        r['appointments'][0]['name'], 
                        r['appointments'][0]['last_known_appointment'].rstrip(" GMT")
                    )
                    print(f"Sent text: {message_sid}")
            print(f"Done checking")

sched.start()
