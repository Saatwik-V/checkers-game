SIZE = 8


def initial_board():
    board = [["."] * SIZE for _ in range(SIZE)]
    for r in range(3):
        for c in range(SIZE):
            if (r + c) % 2 == 1:
                board[r][c] = "B"
    for r in range(5, 8):
        for c in range(SIZE):
            if (r + c) % 2 == 1:
                board[r][c] = "R"
    return board


def move_piece(board, start, end):
    board[end[0]][end[1]] = board[start[0]][start[1]]
    board[start[0]][start[1]] = "."


def remove_captured_piece(board, start, end):
    """Calculates the capture's midpoint and removes the jumped piece from the board."""
    mr = (start[0] + end[0]) // 2
    mc = (start[1] + end[1]) // 2
    captured = board[mr][mc]
    board[mr][mc] = "."
    return captured

