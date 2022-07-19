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
