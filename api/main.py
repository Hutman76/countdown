from datetime import datetime
from fastapi import FastAPI

app = FastAPI()

TARGET_DATE = datetime(2026, 9, 1, 0, 0, 0)

@app.get("/api/countdown")
def get_countdown():
    now = datetime.now()
    delta = TARGET_DATE - now

    if delta.total_seconds() <= 0:
        return {
            "target_timestamp": int(TARGET_DATE.timestamp()),
            "days": 0,
            "hours": 0,
            "minutes": 0,
            "seconds": 0,
            "is_expired": True,
            "title": "September 1, 2026 has arrived!"
        }

    total_seconds = int(delta.total_seconds())

    days = total_seconds // 86400
    total_seconds %= 86400

    hours = total_seconds // 3600
    total_seconds %= 3600

    minutes = total_seconds // 60
    seconds = total_seconds % 60

    return {
        "target_timestamp": int(TARGET_DATE.timestamp()),
        "days": days,
        "hours": hours,
        "minutes": minutes,
        "seconds": seconds,
        "is_expired": False,
        "title": "Countdown to September 1, 2026"
    }