
def climbStairs(n):
    result = []

    def backtrack(current, total):
        if total == n:
            result.append(current.copy())
            return

        if total > n:
            return

        current.append(1)
        backtrack(current, total + 1)
        current.pop()

        current.append(2)
        backtrack(current, total + 2)
        current.pop()

    backtrack([], 0)

    print("Total Ways:", len(result))
    print("Patterns:")

    for pattern in result:
        print(" + ".join(map(str, pattern)))


n = int(input("Enter n: "))
climbStairs(n)
