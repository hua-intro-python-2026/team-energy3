"""Load and save the team's records in data/records.csv."""
import csv

<<<<<<< HEAD
def load_records(path):
    """Return the records from a CSV file at path."""
    records = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                row["kwh"] = float(row["kwh"])
            except (ValueError, TypeError):
                continue
            records.append(row)
    return records
=======
def save_records(records, path):
    """Write the records to a CSV file and return the number of records written."""
    with open(path,"w", encoding="utf-8", newline="") as file:
     writer = csv.DictWriter(file, fieldnames= ["building", "month", "kwh"])
     writer.writeheader()
     for record in records:
        writer.writerow(record)
    return len(records)
    
        

    
>>>>>>> origin/main
