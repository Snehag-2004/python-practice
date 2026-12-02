
def matrixChain(p):
    n = len(p) - 1

    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):

        for i in range(n - length + 1):
            j = i + length - 1

            dp[i][j] = float('inf')

            for k in range(i, j):

                cost = (dp[i][k] + dp[k+1][j]
                        + p[i] * p[k+1] * p[j+1])

                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    def parenthesis(i, j):
        if i == j:
            return "A" + str(i + 1)

        k = split[i][j]

        return "(" + parenthesis(i, k) + " x " + parenthesis(k+1, j) + ")"

    print("Minimum Cost:", dp[0][n-1])
    print("Optimal Parenthesization:", parenthesis(0, n-1))

    def show_steps(i, j):
        if i == j:
            return

        k = split[i][j]

        show_steps(i, k)
        show_steps(k+1, j)

        cost = p[i] * p[k+1] * p[j+1]

        print("Multiply", parenthesis(i, k),
              "and", parenthesis(k+1, j),
              "Cost:", cost)

    print("Multiplication Sequence:")
    show_steps(0, n-1)


p = list(map(int, input("Enter dimensions: ").split()))

matrixChain(p)
