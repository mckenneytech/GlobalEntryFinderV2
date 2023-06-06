import os
from app.config.application import ApplicationEnvironment
from app.config.environment import get_env

env = get_env()

APP_NAME = env.str("APP_NAME", "globalentryfinder")
DEBUG = env.bool("FLASK_DEBUG", True)
VERSION = env.str("RELEASE_VERSION", "")
ENV = env.enum("ENV_NAME", type=ApplicationEnvironment)
HOST = str(os.getenv('HOST'))

# MongoDB
MONGO_URI = str(os.getenv('MONGO_URI'))
MONGODB_NAME = "globalentryfinder"

# Twilio
TWILIO_ACCOUNT_SID = str(os.environ['TWILIO_ACCOUNT_SID'])
TWILIO_AUTH_TOKEN = str(os.environ['TWILIO_AUTH_TOKEN'])
TWILIO_SERVICE_SID = str(os.environ['TWILIO_SERVICE_SID'])
ENABLE_SMS = env.bool('ENABLE_SMS', False)

CLOCK_INTERVAL_IN_MINUTES = int(os.environ['CLOCK_INTERVAL_IN_MINUTES']) or 5
DB_CACHE_EXPIRY_IN_MINUTES = int(os.environ['DB_CACHE_EXPIRY_IN_MINUTES']) or 3
NOTIFICATION_COOLDOWN_IN_MINUTES = int(os.environ['NOTIFICATION_COOLDOWN_IN_MINUTES']) or 60
