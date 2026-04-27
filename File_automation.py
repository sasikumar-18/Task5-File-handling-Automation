import json
import csv

# 1. Write to a text file
with open("data.txt", "w") as f:
    f.write("Hello, this is Task 5\n")
    f.write("Learning File Handling in Python\n")

# 2. Append data
with open("data.txt", "a") as f:
    f.write("Appending new line\n")

# 3. Read file
with open("data.txt", "r") as f:
    print("Text File Content:")
    print(f.read())

# 4. Write JSON file
data = {
    "name": "Sasikumar",
    "role": "Python Intern",
    "skills": ["Python", "File Handling", "Automation"]
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=4)

# 5. Read JSON file
with open("data.json", "r") as f:
    print("\nJSON Data:")
    print(json.load(f))

# 6. Write CSV file
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Role"])
    writer.writerow(["Sasikumar", "Intern"])

# 7. Read CSV file
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    print("\nCSV Data:")
    for row in reader:
        print(" | ".join(row))

# 8. Handle file error
try:
    with open("missing.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("\nError: File not found!")

# 9. Bonus automation
name = input("\nEnter your name: ")
with open("users.txt", "a") as f:
    f.write(name + "\n")
print("User saved successfully!")

print("\nAutomation Task Completed")