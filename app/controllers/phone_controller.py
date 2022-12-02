from multiprocessing.dummy import Array
from typing import List
from urllib.parse import uses_fragment
from twilio.rest import Client

from app import config
from app.constants import Strings
from app.models import User

account_sid = config.TWILIO_ACCOUNT_SID
auth_token = config.TWILIO_AUTH_TOKEN
client = Client(account_sid, auth_token)

def notify_appt_available(
    phone_number: str,
    location_name: str,
    appt_time: str,
):
    print(f"Notifying {phone_number} that appointment is available at {location_name} on {appt_time}")
    message = client.messages.create(
        messaging_service_sid=config.TWILIO_SERVICE_SID,
        body=Strings.available_appt.format(location_name=location_name, appt_time=appt_time),
        to=f'+1{phone_number}'
    )
    return message.sid

def notify_new_user(
    user: User,
):
    print(f"Notifying {user.phone_number} that they are a new user to the service.")
    locations_str = ", ".join(['%d']*len(user.locations)) % tuple(user.locations)
    msg_str = Strings.new_user_notif.format(locations=locations_str)
    if user.no_later_than:
        msg_str += Strings.no_later_than_addendum.format(date=user.no_later_than.date())
    message = client.messages.create(
        messaging_service_sid=config.TWILIO_SERVICE_SID,
        body=msg_str,
        to=f'+1{user.phone_number}'
     )

    return message.sid
