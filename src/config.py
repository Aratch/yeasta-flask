import os
from typing import final


@final
class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "REALLY_BAD_SECRET_KEY_REPLACE_ME"
