
import csv
import json
from io import StringIO

raw_data = """Name,Age,Salary,Join Date
Alice,30,95000,2015-03-01
Bob,,60000,2018-07-15
Charlie,35,Unknown,2024-02-01
Diana,40,110000,2021-11-03"""

# Separate lines
lines = raw_data.splitlines()

# Read CSV data
reader = csv.DictReader(lines)

cleaned_records = []

for row in reader:

    name = row["Name"].strip()
    age = row["Age"].strip()
    salary = row["Salary"].strip()
    join_date = row["Join Date"].strip()

    if not age or not salary or salary == "Unknown":
        continue

    try:
        age = int(age)
        salary = float(salary)

    except ValueError:
        continue

    employee = {
        "name": name,
        "age": age,
        "salary": salary,
        "join_date": join_date
    }

    cleaned_records.append(employee)

# Write JSON file
with open("cleaned_data.json", "w") as f:
    json.dump(cleaned_records, f, indent=2)

print("Cleaned Records:")
print(json.dumps(cleaned_records, indent=2))
print("JSON file created successfully")
