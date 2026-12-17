# member4_routes.py - Member 4: /api/invoices
from flask import Blueprint, jsonify, request
import billing
import chargers as ch
import sessions as sess
from leader_store import data

bp = Blueprint("member4", __name__)


@bp.get("/api/invoices")
def list_invoices():
    found, total = billing.invoices_for_car(data["invoices"], request.args.get("car", ""))
    return jsonify(invoices=found, total=total)


@bp.get("/api/invoices/pending")
def pending():
    return jsonify([s for s in data["sessions"] if s["status"] == "finished"
                    and not billing.invoice_exists(data["invoices"], s["session_id"])])


@bp.post("/api/invoices")
def create_invoice():
    session_id = (request.get_json() or {}).get("session_id")
    s = sess.find_session(data["sessions"], session_id)
    if s is None or s["status"] != "finished":
        return jsonify(error="Session is not finished."), 400
    if billing.invoice_exists(data["invoices"], session_id):
        return jsonify(error="Invoice already exists."), 400
    charger = ch.find_charger(data["chargers"], s["charger_id"])
    return jsonify(billing.create_invoice(data["invoices"], s, charger["type"])), 201
