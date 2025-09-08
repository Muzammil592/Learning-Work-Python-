def isSafe(board, row, col, number):
    for i in range(len(board)):
        if board[i][col] == number:
            return False
        if board[row][i] == number:
            return False

    sr=(row // 3)*3
    sc=(col // 3)*3
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            if board[i][j] == number:
                return False
    return True

def solveSudoko(board, row, col):
    if row == len(board):
        return True

    nrow=0
    ncol=0

    if col != len(board) - 1:
        nrow = row
        ncol= col + 1
    else:
        nrow = row + 1
        ncol= 0

    if board[row][col] != 0:  
        if solveSudoko(board, nrow, ncol):
            return True
    else:
        for i in range(1, 10):
            if isSafe(board, row, col, i):
                board[row][col] = i
                if solveSudoko(board, nrow, ncol):
                    return True
                else:
                    board[row][col] = 0  

    return False


board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

sol=solveSudoko(board, 0, 0)

if sol==True:
    for row in board:
       print(row)

else:
    print("Invalid Board Entries, can not solved")
