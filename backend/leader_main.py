# main menu - leader
# run with: python leader_main.py

import sessions as sess
import chargers as ch
import pricing
import reports
import billing
import validation
import stats
import auth


def make_chargers():
    charger_list = []
    for i in range(1, 7):
        if i <= 3:
            charger_type = "fast"
            price = 7
        else:
            charger_type = "slow"
            price = 4
        charger = {"id": i, "type": charger_type, "price_per_kwh": price, "status": "available"}
        charger_list.append(charger)
    charger_list[5]["status"] = "out_of_service"
    return charger_list


def ask_number(message):
    text = input(message)
    while not text.isdigit():
        print("numbers only")
        text = input(message)
    return int(text)


def is_empty(items, message):
    if len(items) == 0:
        print(message)
        return True
    return False


def print_charger(c):
    print("charger", c["id"], "|", c["type"], "|", c["price_per_kwh"], "per kWh |", c["status"])


def print_session(s):
    print("session", s["session_id"], "| car", s["car"], "| charger", s["charger_id"],
          "| battery", round(sess.current_charge(s)), "%")


def print_invoice(inv):
    print("invoice", inv["invoice_id"])
    print("session:", inv["session_id"])
    print("car:", inv["car"])
    print("energy:", inv["kwh"], "kWh")
    print("total:", inv["total"])


def pick_session(session_list, allowed, message):
    session_id = ask_number(message)
    session = sess.find_session(session_list, session_id)
    if session == None or session not in allowed:
        print("that session is not in the list")
        return None
    return session


def login():
    for tries in range(3):
        username = input("username: ")
        password = input("password: ")
        role = auth.login(username, password)
        if role != None:
            print("welcome", username)
            return role
        print("wrong username or password")
    return None


def show_chargers(charger_list):
    if is_empty(charger_list, "no chargers"):
        return
    for c in charger_list:
        print_charger(c)


def show_active(session_list):
    active = reports.active_sessions(session_list)
    if is_empty(active, "no active sessions"):
        return
    for s in active:
        print_session(s)


def start_session(charger_list, session_list):
    car = input("car plate: ").strip()
    if not validation.is_valid_plate(car):
        print("plate cannot be empty")
        return

    battery = ask_number("battery % (0-99): ")
    if battery >= sess.FULL_CHARGE:
        print("battery is full, no need to charge")
        return

    charger_type = input("charger type (fast/slow): ").strip().lower()
    free = ch.filter_chargers(charger_list, charger_type, "available")
    if is_empty(free, "no free charger of this type, please wait"):
        return

    show_chargers(free)
    charger = ch.find_charger(charger_list, ask_number("charger id: "))
    if charger == None or charger not in free:
        print("that charger is not free")
        return

    rate = pricing.RATE[charger["type"]]
    session = sess.create_session(session_list, car, charger["id"], battery, rate)
    ch.change_status(charger_list, charger["id"], "busy")
    print("session", session["session_id"], "started")


def end_session(charger_list, session_list):
    active = reports.active_sessions(session_list)
    if is_empty(active, "no active sessions"):
        return

    show_active(session_list)
    session = pick_session(session_list, active, "session id to end: ")
    if session == None:
        return

    kwh = sess.estimate_kwh(session)
    sess.end_session(session, kwh)
    ch.change_status(charger_list, session["charger_id"], "available")
    print("session ended,", kwh, "kWh in", round(sess.session_duration_minutes(session), 1), "minutes")


def make_invoice(charger_list, session_list, invoice_list):
    waiting = []
    for s in session_list:
        if s["status"] == "finished" and not billing.invoice_exists(invoice_list, s["session_id"]):
            waiting.append(s)
    if is_empty(waiting, "nothing to invoice"):
        return

    for s in waiting:
        print("session", s["session_id"], "| car", s["car"], "|", s["kwh"], "kWh")
    session = pick_session(session_list, waiting, "session id to invoice: ")
    if session == None:
        return

    charger = ch.find_charger(charger_list, session["charger_id"])
    print_invoice(billing.create_invoice(invoice_list, session, charger["type"]))


def show_invoices(invoice_list):
    car = input("car plate (Enter for all): ").strip()
    result = billing.invoices_for_car(invoice_list, car)
    if is_empty(result[0], "no invoices found"):
        return
    for inv in result[0]:
        print_invoice(inv)
    print("total:", result[1])


def show_statistics(session_list, invoice_list):
    print("total revenue:", stats.total_revenue(invoice_list))
    print("most used charger:", stats.most_used_charger(session_list))
    print("average charging time:", stats.average_duration(session_list), "minutes")
    print("sessions per day:", stats.sessions_per_day(session_list))


def show_menu(role):
    options = ["1. show all chargers", "2. show free chargers", "3. start a session",
               "4. end a session", "5. show active sessions", "6. create an invoice",
               "7. show invoices"]
    if role == "manager":
        options.append("8. statistics")
    options.append("0. exit")

    print("===== EV CHARGING STATION =====")
    for option in options:
        print(option)


def main():
    role = login()
    if role == None:
        print("too many wrong tries")
        return

    charger_list = make_chargers()
    session_list = []
    invoice_list = []

    choice = ""
    while choice != "0":
        print()
        show_menu(role)
        choice = input("choose: ").strip()
        print()

        if choice == "1":
            show_chargers(charger_list)
        elif choice == "2":
            show_chargers(ch.filter_chargers(charger_list, None, "available"))
        elif choice == "3":
            start_session(charger_list, session_list)
        elif choice == "4":
            end_session(charger_list, session_list)
        elif choice == "5":
            show_active(session_list)
        elif choice == "6":
            make_invoice(charger_list, session_list, invoice_list)
        elif choice == "7":
            show_invoices(invoice_list)
        elif choice == "8" and role == "manager":
            show_statistics(session_list, invoice_list)
        elif choice == "0":
            print("bye")
        else:
            print("invalid choice")


main()