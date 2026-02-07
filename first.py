# 4-Queen problem using CSP / Backtracking

N = 4  # board size


# function to check if a queen can be placed safely
def is_safe(board, row, col):
    # check same column
    for r in range(row):
        if board[r] == col:
            return False

    # check upper-left diagonal
    for r, c in zip(range(row - 1, -1, -1), range(col - 1, -1, -1)):
        if board[r] == c:
            return False

    # check upper-right diagonal
    for r, c in zip(range(row - 1, -1, -1), range(col + 1, N)):
        if board[r] == c:
            return False

    return True


# recursive backtracking function
def solve_n_queens(board, row):
    if row == N:
        return [board[:]]  # store solution

    solutions = []
    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col
            solutions.extend(solve_n_queens(board, row + 1))
            board[row] = -1  # backtrack
    return solutions


# initialize the board
board = [-1] * N
solutions = solve_n_queens(board, 0)

# display all valid solutions
print("All solutions for 4-queens problem:")
for sol in solutions:
    print(sol)
