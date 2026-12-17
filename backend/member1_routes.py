# member1_routes.py - Member 1: /api/sessions
from flask import Blueprint, jsonify, request
import sessions as sess
import chargers as ch
import pricing
import validation
from leader_store import data

bp = Blueprint("member1", __name__)


def as_json(s):                      # session + the live numbers calculated in Python
    return {**s, "charge": round(sess.current_charge(s)),
            "minutes": round(sess.session_duration_minutes(s), 1)}


@bp.get("/api/sessions")
def list_sessions():
    return jsonify([as_json(s) for s in data["sessions"]])


@bp.post("/api/sessions")
def start_session():
    body = request.get_json() or {}
    car = body.get("car", "")
    if not validation.is_valid_plate(car):
        return jsonify(error="Enter the car plate."), 400
    if not validation.is_valid_battery(body.get("charge")):
        return jsonify(error="Battery must be 0 to 99."), 400
    charger = ch.find_charger(data["chargers"], body.get("charger_id"))
    if charger is None:
        return jsonify(error="Charger does not exist."), 404
    if charger["status"] != "available":
        return jsonify(error="Charger is not available."), 400
    s = sess.create_session(data["sessions"], car.strip(), charger["id"],
                            float(body["charge"]), pricing.RATE[charger["type"]])
    ch.change_status(data["chargers"], charger["id"], "busy")
    return jsonify(as_json(s)), 201


@bp.put("/api/sessions/<int:session_id>/end")
def end_session(session_id):
    s = sess.find_session(data["sessions"], session_id)
    if s is None or s["status"] != "active":
        return jsonify(error="Session is not active."), 400
    sess.end_session(s, sess.estimate_kwh(s))
    ch.change_status(data["chargers"], s["charger_id"], "available")
    return jsonify(as_json(s))
