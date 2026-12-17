# validation.py - PLACEHOLDER for Member 4's real file.
def is_valid_plate(text):
    return isinstance(text, str) and text.strip() != ""


def is_valid_battery(value):
    try:
        return 0 <= float(value) < 100
    except (TypeError, ValueError):
        return False
