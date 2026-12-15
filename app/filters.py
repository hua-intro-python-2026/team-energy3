def readings_for(readings, building):
    """η συνάρτηση επιστρέφει μία λίστα με τις μετρήσεις του κτιρίου που ζητάμε κάθε φορά"""
    result=[]
    for reading in readings:
        if reading["building"] == building:
           result.append(reading)
    return result       

