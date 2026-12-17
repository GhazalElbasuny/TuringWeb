# billing.py - PLACEHOLDER for Member 4's real file.
import pricing


def create_invoice(invoices, session, charger_type):
    invoice = {"invoice_id": len(invoices) + 1, "session_id": session["session_id"],
               "car": session["car"], "kwh": session["kwh"],
               "total": pricing.calculate_cost(charger_type, session["kwh"])}
    invoices.append(invoice)
    return invoice


def invoice_exists(invoices, session_id):
    return any(i["session_id"] == session_id for i in invoices)


def invoices_for_car(invoices, car):
    found = [i for i in invoices if not car or car.lower() in i["car"].lower()]
    return found, round(sum(i["total"] for i in found), 2)
