# chargers.py - PLACEHOLDER for Member 2's real file. Keep the function names.
STATUSES = ["available", "busy", "out_of_service"]


def find_charger(chargers, charger_id):
    for c in chargers:
        if c["id"] == charger_id:
            return c
    return None


def change_status(chargers, charger_id, status):
    c = find_charger(chargers, charger_id)
    if c is None or status not in STATUSES:
        return False
    c["status"] = status
    return True


def add_charger(chargers, charger_type, price):
    new_id = max([c["id"] for c in chargers], default=0) + 1
    charger = {"id": new_id, "type": charger_type, "price_per_kwh": price, "status": "available"}
    chargers.append(charger)
    return charger


def remove_charger(chargers, charger_id):
    c = find_charger(chargers, charger_id)
    if c is None:
        return False
    chargers.remove(c)
    return True


def filter_chargers(chargers, charger_type=None, status=None):
    return [c for c in chargers
            if (not charger_type or c["type"] == charger_type)
            and (not status or c["status"] == status)]


def station_report(chargers):
    return {s: len([c for c in chargers if c["status"] == s]) for s in STATUSES}
