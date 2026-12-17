# member2_routes.py - Member 2: /api/chargers
from flask import Blueprint, jsonify, request
import chargers as ch
import sessions as sess
import pricing
from leader_store import data

bp = Blueprint("member2", __name__)


@bp.get("/api/chargers")
def list_chargers():
    return jsonify(ch.filter_chargers(data["chargers"], request.args.get("type"),
                                      request.args.get("status")))


@bp.get("/api/chargers/report")
def report():
    return jsonify(ch.station_report(data["chargers"]))


@bp.post("/api/chargers")
def add_charger():
    charger_type = (request.get_json() or {}).get("type")
    if charger_type not in pricing.PRICE:
        return jsonify(error="Type must be fast or slow."), 400
    return jsonify(ch.add_charger(data["chargers"], charger_type, pricing.PRICE[charger_type])), 201


@bp.put("/api/chargers/<int:charger_id>")
def set_status(charger_id):
    status = (request.get_json() or {}).get("status")
    if not ch.change_status(data["chargers"], charger_id, status):
        return jsonify(error="Charger or status is not valid."), 400
    return jsonify(ch.find_charger(data["chargers"], charger_id))


@bp.delete("/api/chargers/<int:charger_id>")
def delete_charger(charger_id):
    if sess.active_sessions_per_charger(data["sessions"]).get(charger_id):
        return jsonify(error="Cannot delete a charger with an active session."), 400
    if not ch.remove_charger(data["chargers"], charger_id):
        return jsonify(error="Charger does not exist."), 404
    return jsonify(message="Deleted")
