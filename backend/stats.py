# stats.py - PLACEHOLDER for Member 5's real file.
import sessions as sess


def total_revenue(invoices):
    return round(sum(i["total"] for i in invoices), 2)


def sessions_per_charger(session_list):
    counts = {}
    for s in session_list:
        counts[s["charger_id"]] = counts.get(s["charger_id"], 0) + 1
    return counts


def most_used_charger(session_list):
    counts = sessions_per_charger(session_list)
    return max(counts, key=counts.get) if counts else None


def average_duration(session_list):
    done = [s for s in session_list if s["status"] == "finished"]
    if not done:
        return 0
    return round(sum(sess.session_duration_minutes(s) for s in done) / len(done), 1)


def sessions_per_day(session_list):
    days = {}
    for s in session_list:
        days[s["start"][:10]] = days.get(s["start"][:10], 0) + 1
    return days
