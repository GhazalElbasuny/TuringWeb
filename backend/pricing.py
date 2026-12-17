# pricing.py - PLACEHOLDER for Member 3's real file.
PRICE = {"fast": 7, "slow": 4}     # per kWh
RATE = {"fast": 2, "slow": 1}      # battery % gained per minute


def calculate_cost(charger_type, kwh):
    return round(PRICE[charger_type] * kwh, 2)
