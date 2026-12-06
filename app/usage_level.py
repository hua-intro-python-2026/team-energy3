def usage_level (kwh):
    if(kwh < 100):
        return "Low Usage"
    elif(kwh <= 200):
        return "Medium Usage"
    else:
        return "High Usage"