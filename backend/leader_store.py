# leader_store.py - Leader: shared data lists + save/load to data.json
import json, os

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
data = {"chargers": [], "sessions": [], "invoices": []}   # the 3 shared lists


def save():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


def load():
    if os.path.exists(FILE):
        with open(FILE) as f:
            saved = json.load(f)
        for key in data:
            data[key][:] = saved.get(key, [])
    if not data["chargers"]:                       # first run: 6 demo chargers
        for i, (t, p) in enumerate([("fast", 7)] * 3 + [("slow", 4)] * 3, start=1):
            data["chargers"].append({"id": i, "type": t, "price_per_kwh": p, "status": "available"})
        data["chargers"][5]["status"] = "out_of_service"
        save()
