# member3_routes.py - Member 3: pricing and reports
from flask import Blueprint, jsonify, request
import pricing
import reports
import sessions as sess
from leader_store import data

bp = Blueprint("member3", __name__)


def with_charge(s):
    return {**s, "charge": round(sess.current_charge(s))}


@bp.get("/api/pricing/calculate")
def calculate():
    charger_type = request.args.get("type")
    try:
        kwh = float(request.args.get("kwh", ""))
    except ValueError:
        return jsonify(error="Enter a positive kWh."), 400
    if charger_type not in pricing.PRICE or kwh <= 0:
        return jsonify(error="Enter a positive kWh."), 400
    return jsonify(cost=pricing.calculate_cost(charger_type, kwh))


@bp.get("/api/reports/active")
def active():
    return jsonify([with_charge(s) for s in reports.active_sessions(data["sessions"])])


@bp.get("/api/reports/sessions")
def search():
    charger = request.args.get("charger")
    found = reports.search_sessions(data["sessions"], request.args.get("car", ""),
                                    request.args.get("day", ""),
                                    int(charger) if charger else None)
    return jsonify(found)
