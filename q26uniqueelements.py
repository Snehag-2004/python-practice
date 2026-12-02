
n = int(input("Enter array size: "))

arr = list(map(int, input().split()))

unique = []
total = 0

for i in arr:
    if arr.count(i) == 1:
        unique.append(i)
        total += i

print("Unique Elements:", *unique if unique else "None")
print("Sum:", total)
