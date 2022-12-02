from enum import IntEnum


class SubscriptionType(IntEnum):
    LIFETIME = 0

class Strings:
    new_user_notif = 'Welcome! You are now signed up for SMS alerts for available appts at the following locations {locations}'
    no_later_than_addendum = ' and will get notifications for availability earlier than {date}'
    available_appt = 'Appt available at {location_name} on {appt_time}. \nClick here to schedule now https://ttp.cbp.dhs.gov/dashboard'