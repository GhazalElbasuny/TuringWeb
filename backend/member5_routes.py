# member5_routes.py - Member 5: /api/login and /api/stats
from flask import Blueprint, jsonify, request
import auth
import stats
from leader_store import data

bp = Blueprint("member5", __name__)


@bp.post("/api/login")
def login():
    body = request.get_json() or {}
    role = auth.login(body.get("username", ""), body.get("password", ""))
    if role is None:
        return jsonify(error="Wrong username or password."), 401
    return jsonify(role=role)


@bp.get("/api/stats")
def get_stats():
    if request.headers.get("X-Role") != "manager":      # demo-level protection only
        return jsonify(error="Only a manager can see statistics."), 403
    s = data["sessions"]
    return jsonify(revenue=stats.total_revenue(data["invoices"]),
                   most_used=stats.most_used_charger(s),
                   avg_minutes=stats.average_duration(s), sessions=len(s),
                   per_charger=stats.sessions_per_charger(s),
                   per_day=stats.sessions_per_day(s))
