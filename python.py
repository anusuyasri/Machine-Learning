import csv
import random

headers = ["ID", "Age", "Salary", "Score", "Rating"]

with open("sample_data.csv", mode="w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=headers)
    writer.writeheader()

    for _ in range(10):
        row = {
            "ID": random.randint(1, 100),
            "Age": random.randint(18, 60),
            "Salary": random.randint(20000, 80000),
            "Score": random.randint(1, 100),
            "Rating": round(random.random(), 2)
        }
        writer.writerow(row)

print("CSV created with DictWriter!")
