
n = int(input("Enter matrix size: "))

matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Transpose matrix
for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# Reverse each row
for i in range(n):
    matrix[i].reverse()

print("Rotated Matrix:")

for row in matrix:
    print(*row)
