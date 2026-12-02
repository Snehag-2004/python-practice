
def solveMaze(maze, n):

    solution = [[0] * n for i in range(n)]

    def backtrack(x, y):

        if x == n-1 and y == n-1:
            solution[x][y] = 1
            return True

        if (x < 0 or y < 0 or x >= n or y >= n
                or maze[x][y] == 0 or solution[x][y] == 1):
            return False

        solution[x][y] = 1

        # Down
        if backtrack(x+1, y):
            return True

        # Right
        if backtrack(x, y+1):
            return True

        # Up
        if backtrack(x-1, y):
            return True

        # Left
        if backtrack(x, y-1):
            return True

        solution[x][y] = 0

        return False

    if backtrack(0, 0):
        print("Solution Path:")

        for row in solution:
            print(*row)

    else:
        print("No solution exists")


n = int(input("Enter maze size: "))

maze = []

for i in range(n):
    row = list(map(int, input().split()))
    maze.append(row)

solveMaze(maze, n)
