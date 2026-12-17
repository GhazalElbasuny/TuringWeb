# auth.py - PLACEHOLDER for Member 5's real file.
USERS = {"manager": ("1234", "manager"), "employee": ("1234", "employee")}


def login(username, password):
    user = USERS.get(username)
    if user and user[0] == password:
        return user[1]          # the role
    return None
