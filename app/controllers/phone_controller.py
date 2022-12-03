from multiprocessing.dummy import Array
from twilio.rest import Client

from app import config
from app.constants import Strings
from app.models import User

account_sid = config.TWILIO_ACCOUNT_SID
auth_token = config.TWILIO_AUTH_TOKEN
client = Client(account_sid, auth_token)


def _send_sms(
    body: str,
    to_number: str,
) -> int:
    print(f"Sending SMS to {to_number}: {body}")
    return (
        client.messages.create(
            messaging_service_sid=config.TWILIO_SERVICE_SID,
            body=body,
            to=f'+1{to_number}',
        ).sid if config.ENABLE_SMS 
        else 0
    )

def notify_appt_available(
    phone_number: str,
    location_name: str,
    appt_time: str,
):
    print(f"Notifying {phone_number} that appointment is available at {location_name} on {appt_time}")

    return _send_sms(
        Strings.available_appt.format(location_name=location_name, appt_time=appt_time),
        phone_number,
    )


def notify_new_user(
    user: User,
):
    print(f"Notifying {user.phone_number} that they are a new user to the service.")
    locations_str = ", ".join(['%d']*len(user.locations)) % tuple(user.locations)
    msg_str = Strings.new_user_notif.format(locations=locations_str)
    if user.no_later_than:
        msg_str += Strings.no_later_than_addendum.format(date=user.no_later_than.date())

    return _send_sms(
        msg_str,
        user.phone_number,
    )
