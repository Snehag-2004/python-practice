
from collections import Counter
from functools import reduce
import random
from datetime import date

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

averages = {}
grades = []

for name, marks in students.items():

    total = reduce(lambda x, y: x + y, marks)
    average = total / len(marks)

    averages[name] = average

    print(name, "Total:", total, "Average:", round(average, 2))

    if average >= 90:
        grades.append("A")
    elif average >= 80:
        grades.append("B")
    elif average >= 70:
        grades.append("C")
    elif average >= 60:
        grades.append("D")
    else:
        grades.append("F")

highest = max(averages, key=averages.get)

print("\nHighest Average:", highest)
print("Random Student:", random.choice(list(students.keys())))
print("Current Date:", date.today())
print("Grade Classification:", Counter(grades))
