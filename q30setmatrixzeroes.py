
m, n = map(int, input().split())

matrix = []

for i in range(m):
    row = list(map(int, input().split()))
    matrix.append(row)

rows = set()
cols = set()

# Find positions of zeros
for i in range(m):
    for j in range(n):
        if matrix[i][j] == 0:
            rows.add(i)
            cols.add(j)

# Set entire rows and columns to zero
for i in range(m):
    for j in range(n):
        if i in rows or j in cols:
            matrix[i][j] = 0

# Print matrix
for row in matrix:
    print(*row)
