def usage_level (kwh):
    """Classify  consumption into a usage level.

        kwh < 0           -> "Invalid input"
        0 <= kwh < 100    -> "low"
        100 <= kwh <= 200 -> "normal"
        kwh > 200         -> "high"

    Returns:
        str: "low", "normal", "high", or "Invalid input" for negative values.
    """
    if(kwh < 0):
        return "Invalid input"
    elif(kwh < 100):
        return "low"
    elif(kwh <= 200):
        return "normal"
    elif(kwh > 200):
        return "high"
