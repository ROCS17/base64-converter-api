import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    API_KEY = os.environ.get("API_KEY")


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


contra = Config.API_KEY
config = {"development": DevelopmentConfig, "production": ProductionConfig}
