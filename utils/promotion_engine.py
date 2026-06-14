from datetime import datetime

def get_action(last_sale_date):

    days = (
        datetime.today() -
        datetime.strptime(last_sale_date, "%Y-%m-%d")
    ).days

    if days >= 90:
        return days, "Clearance Sale"

    elif days >= 60:
        return days, "20% Discount"

    elif days >= 30:
        return days, "Warning"

    return days, "Normal"