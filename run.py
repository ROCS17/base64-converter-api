import os
from src import create_app
from config import config

env = os.environ.get("FLASK_ENV", "development")
app = create_app(config.get(env))

if __name__ == "__main__":
    app.run()
