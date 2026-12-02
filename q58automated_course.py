
from collections import defaultdict
from itertools import combinations
from functools import reduce
import random
import sys
from datetime import date

students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 80),
    ("Arun", "AI", 88),
    ("Sneha", "AI", 90),
    ("Ravi", "AI", 76),
    ("Meena", "Data Science", 84),
    ("Vikas", "Data Science", 81),
    ("Pooja", "Data Science", 89),
    ("Akash", "Cyber Security", 75),
    ("Divya", "Cyber Security", 93)
]

if len(sys.argv) < 2:
    print("Enter team size")
    sys.exit()

size = int(sys.argv[1])

departments = defaultdict(list)

for name, dept, marks in students:
    departments[dept].append((name, marks))

print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", size)
print("Allocation Date:", date.today())

department = "CSE"

possible = list(combinations(departments[department], size))

if not possible:
    print("No possible team")
    sys.exit()

team = random.sample(possible, 1)[0]

print("Department:", department)
print("Selected Team:")

marks_list = []

for i, (name, marks) in enumerate(team, 1):
    print(i, name, "-", marks)
    marks_list.append(marks)

total = reduce(lambda x, y: x + y, marks_list)

average = total / size

print("Total Marks:", total)
print("Average Marks:", format(average, ".2f"))
