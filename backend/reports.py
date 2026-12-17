# reports.py - PLACEHOLDER for Member 3's real file.
def active_sessions(sessions):
    return [s for s in sessions if s["status"] == "active"]


def search_sessions(sessions, car="", day="", charger_id=None):
    return [s for s in sessions
            if (not car or car.lower() in s["car"].lower())
            and (not day or s["start"].startswith(day))
            and (charger_id is None or s["charger_id"] == charger_id)]
