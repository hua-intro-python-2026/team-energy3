class Reading:
    """Αντιπροσωπεύει μία μέτρηση κατανάλωσης ενέργειας για ένα κτίριο και ένα μήνα."""

    def __init__(self, building, month, kwh):
        if kwh <0:
         raise ValueError 
        self.building = building
        self.month = month
        self.kwh = kwh


    def __repr__(self):
        return f"Reading ({self.building!r}, {self.month!r}, {self.kwh!r})"
    
                                               
    def to_dict(self):
        return {"building":self.building, "month":self.month,"kwh":self.kwh}

    
    def is_high(self, threshold):
        return self.kwh > threshold
    
     
