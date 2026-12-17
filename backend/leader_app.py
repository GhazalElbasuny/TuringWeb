# leader_app.py - Leader: starts Flask, registers every member's routes, saves after changes
import os
from flask import Flask, request
import leader_store
from member1_routes import bp as member1
from member2_routes import bp as member2
from member3_routes import bp as member3
from member4_routes import bp as member4
from member5_routes import bp as member5

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "web")
app = Flask(__name__, static_folder=WEB, static_url_path="")
for blueprint in (member1, member2, member3, member4, member5):
    app.register_blueprint(blueprint)


@app.get("/")
def home():
    return app.send_static_file("leader_index.html")


@app.after_request
def save_after_change(response):
    if request.method != "GET":
        leader_store.save()
    return response

leader_store.load()
if __name__ == "__main__":
    leader_store.load()
    app.run(debug=True)
