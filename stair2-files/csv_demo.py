import csv

with open("stair2-files\\people.csv", "r") as file:
    reader = csv.DictReader(file)
    age_values = []
    for row in reader:
        print(f"{row['Name']} from {row['City']} is {int(row['Age'])} old.")
        age_values.append(int(row['Age']))
    print("average age of these three people:", sum(age_values) / len(age_values))
