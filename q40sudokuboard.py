def isValid(board):

    for i in range(9):

        row = [x for x in board[i] if x != '.']

        if len(row) != len(set(row)):
            print("Duplicate found in row", i + 1)
            return False

        col = [board[j][i] for j in range(9) if board[j][i] != '.']

        if len(col) != len(set(col)):
            print("Duplicate found in column", i + 1)
            return False

    for r in range(0, 9, 3):
        for c in range(0, 9, 3):

            box = []

            for i in range(r, r + 3):
                for j in range(c, c + 3):

                    if board[i][j] != '.':
                        box.append(board[i][j])

            if len(box) != len(set(box)):
                print("Duplicate found in 3x3 sub-grid")
                return False

    return True


def solve(board):

    for i in range(9):
        for j in range(9):

            if board[i][j] == '.':

                for num in '123456789':

                    board[i][j] = num

                    if isValidSilent(board) and solve(board):
                        return True

                    board[i][j] = '.'

                return False

    return True


def isValidSilent(board):

    for i in range(9):

        row = [x for x in board[i] if x != '.']
        if len(row) != len(set(row)):
            return False

        col = [board[j][i] for j in range(9) if board[j][i] != '.']
        if len(col) != len(set(col)):
            return False

    for r in range(0, 9, 3):
        for c in range(0, 9, 3):

            box = []

            for i in range(r, r + 3):
                for j in range(c, c + 3):
                    if board[i][j] != '.':
                        box.append(board[i][j])

            if len(box) != len(set(box)):
                return False

    return True


board = []

print("Enter Sudoku board (9 rows):")

for i in range(9):
    row = input().split()
    board.append(row)

if isValid(board):

    print("Valid Sudoku: true")

    if solve(board):

        print("Completed Sudoku:")

        for row in board:
            print(" ".join(row))

    else:
        print("No solution found")

else:
    print("Valid Sudoku: false")
