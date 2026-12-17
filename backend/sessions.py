# sessions.py - PLACEHOLDER for Member 1's real file. Keep the function names.
from datetime import datetime

TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
FULL_CHARGE = 100
BATTERY_KWH = 50


def needs_charging(charge):
    return 0 <= charge < FULL_CHARGE


def create_session(sessions, car, charger_id, start_charge, charge_rate):
    session = {"session_id": len(sessions) + 1, "car": car, "charger_id": charger_id,
               "start": datetime.now().strftime(TIME_FORMAT), "end": None, "kwh": 0,
               "status": "active", "start_charge": start_charge, "charge_rate": charge_rate}
    sessions.append(session)
    return session


def find_session(sessions, session_id):
    for s in sessions:
        if s["session_id"] == session_id:
            return s
    return None


def session_duration_minutes(session):
    start = datetime.strptime(session["start"], TIME_FORMAT)
    end = datetime.strptime(session["end"], TIME_FORMAT) if session["end"] else datetime.now()
    return (end - start).total_seconds() / 60


def current_charge(session):
    minutes = session_duration_minutes(session)
    return min(FULL_CHARGE, session["start_charge"] + minutes * session["charge_rate"])


def estimate_kwh(session):
    return round((current_charge(session) - session["start_charge"]) / 100 * BATTERY_KWH, 1)


def end_session(session, kwh):
    if session["status"] != "active":
        return False
    session["end"] = datetime.now().strftime(TIME_FORMAT)
    session["kwh"] = kwh
    session["status"] = "finished"
    return True


def active_sessions_per_charger(sessions):
    counts = {}
    for s in sessions:
        if s["status"] == "active":
            counts[s["charger_id"]] = counts.get(s["charger_id"], 0) + 1
    return counts
