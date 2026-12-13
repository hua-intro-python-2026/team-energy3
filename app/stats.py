def peak_month(readings, building):
    """Returns month with the biggest kwh usage.
    """
    kwh = None
    month = None
    for i in readings:
        if i["building"] == building:
            if kwh is None or i["kwh"] > kwh:
                kwh = i["kwh"]
                month = i["month"]
    return month