
def oddSum(nums):
    total = 0

    for i in nums:
        if i % 2 != 0:
            total += i

    return total


nums = [1, 2, 3, 4, 5, 6]

print(oddSum(nums))
