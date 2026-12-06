def usage_level (kwh):
    if(kwh < 0):
        return "Invalid input"
    elif(kwh < 100):
        return "low"
    elif(kwh <= 200):
        return "normal"
    elif(kwh > 200):
        return "high"
