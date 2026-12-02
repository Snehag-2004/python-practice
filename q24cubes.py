
a, b = map(int, input().split())

total = 0

for i in range(a, b + 1):
    total += i ** 3

print(total)
