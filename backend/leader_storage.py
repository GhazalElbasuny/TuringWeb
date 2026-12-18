# leader_storage.py - Leader: save and load the data in a JSON file
# The file is called data.json and is shared with the web version.

import json
import os

# the file is saved next to this python file
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")


def default_chargers():
    """Returns the 6 chargers we start with the first time."""
    chargers = []
    for i in range(1, 7):
        if i <= 3:
            charger_type = "fast"
            price = 7
        else:
            charger_type = "slow"
            price = 4
        chargers.append({"id": i, "type": charger_type,
                         "price_per_kwh": price, "status": "available"})
    chargers[5]["status"] = "out_of_service"      # one broken charger for testing
    return chargers


def save_data(charger_list, session_list, invoice_list):
    """Saves the three lists into data.json."""
    data = {"chargers": charger_list,
            "sessions": session_list,
            "invoices": invoice_list}
    file = open(FILE_NAME, "w")
    json.dump(data, file, indent=2)
    file.close()


def load_data():
    """Reads data.json and returns three lists: chargers, sessions, invoices.
    If the file does not exist yet, it starts with the default chargers."""
    if not os.path.exists(FILE_NAME):
        return default_chargers(), [], []

    file = open(FILE_NAME, "r")
    data = json.load(file)
    file.close()

    charger_list = data.get("chargers", [])
    session_list = data.get("sessions", [])
    invoice_list = data.get("invoices", [])
    if len(charger_list) == 0:
        charger_list = default_chargers()
    return charger_list, session_list, invoice_list
