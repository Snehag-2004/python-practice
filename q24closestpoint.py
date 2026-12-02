
import math

n = int(input("Enter number of points: "))

points = []

for i in range(n):
    x, y = map(int, input().split())
    points.append((x, y))

minimum = float('inf')

for i in range(n):
    for j in range(i + 1, n):
        x1, y1 = points[i]
        x2, y2 = points[j]

        distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

        if distance < minimum:
            minimum = distance

print("Minimum Distance:", minimum)
