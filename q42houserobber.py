
nums = list(map(int, input().split()))

prev1 = 0
prev2 = 0

for money in nums:
    current = max(prev1, prev2 + money)

    prev2 = prev1
    prev1 = current

print("Maximum Money:", prev1)
