import csv

# Reading the file you just created as a Dictionary
with open("student.csv", "r") as file:
    reader = csv.DictReader(file)
    
    print(f"{'Name':<10} | {'Marks'}")
    print("-" * 20)
    for row in reader:
        # No more row[1] or row[2]—just use the header names!
        print(f"{row['Name']:<10} | {row['Marks']}")