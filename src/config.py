import os

basedir = os.path.abspath(os.path.dirname(__file__))
from typing import final


@final
class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "REALLY_BAD_SECRET_KEY_REPLACE_ME"
    # TODO: Move SQLite database file into runtime data dir later down the road
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL"
    ) or "sqlite:///" + os.path.join(basedir, "app.db")
