# EV Charging Station - Python + Web (bonus)

## Run
```
pip install flask
cd backend
python leader_app.py
```
Open http://127.0.0.1:5000  (demo login: manager / 1234)

## Who owns what
| Owner | Web files (web/) | Routes (backend/) |
|---|---|---|
| Member 1 | member1_sessions.html/.css/.js | member1_routes.py, sessions.py |
| Member 2 | member2_chargers.html/.css/.js | member2_routes.py, chargers.py |
| Member 3 | member3_reports.html/.css/.js | member3_routes.py, pricing.py, reports.py |
| Member 4 | member4_invoices.html/.css/.js | member4_routes.py, billing.py, validation.py |
| Member 5 | member5_stats.html/.css/.js | member5_routes.py, stats.py, auth.py |
| Leader | leader_index.html/.js, leader_style.css, leader_api.js | leader_app.py, leader_store.py |

The Python modules in backend/ (sessions.py, chargers.py ...) are PLACEHOLDERS so the web runs today.
Each member replaces their own file with their real code, keeping the same function names.
