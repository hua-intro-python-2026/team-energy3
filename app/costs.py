def energy_cost(kwh, price_per_kwh):
    """"Return the energy cost in euros from the usage in kWh and the price per kWh, rounded to two decimal places"""
    cost = kwh * price_per_kwh
    return round(cost, 2)