SIZE = 8


def is_king(piece):
    return piece in ("RK", "BK")


def simple_move(board, player, start, end):
    sr, sc = start
    er, ec = end
    if not (0 <= sr < SIZE and 0 <= sc < SIZE and 0 <= er < SIZE and 0 <= ec < SIZE):
        return False
    piece = board[sr][sc]
    if piece not in (player, player + "K"):
        return False
    if board[er][ec] != ".":
        return False
    if abs(ec - sc) != 1:
        return False

    if is_king(piece):
        return abs(er - sr) == 1
    else:
        direction = -1 if player == "R" else 1
        return er - sr == direction


def capture_move(board, player, start, end):
    sr, sc = start
    er, ec = end
    if not (0 <= sr < SIZE and 0 <= sc < SIZE and 0 <= er < SIZE and 0 <= ec < SIZE):
        return False
    piece = board[sr][sc]
    if piece not in (player, player + "K"):
        return False
    if board[er][ec] != ".":
        return False
    if abs(ec - sc) != 2:
        return False

    mr, mc = (sr + er) // 2, (sc + ec) // 2
    opponent = "B" if player == "R" else "R"
    if board[mr][mc] not in (opponent, opponent + "K"):
        return False

    if is_king(piece):
        return abs(er - sr) == 2
    else:
        direction = -1 if player == "R" else 1
        return er - sr == 2 * direction


def promote_at(board, pos):
    """Promotes a piece at pos if it reached the opponent's back row.
    Returns True if a promotion occurred, False otherwise."""
    r, c = pos
    if r == 0 and board[r][c] == "R":
        board[r][c] = "RK"
        return True
    if r == SIZE - 1 and board[r][c] == "B":
        board[r][c] = "BK"
        return True
    return False


def promote(board):
    promoted = False
    for c in range(SIZE):
        if board[0][c] == "R":
            board[0][c] = "RK"
            promoted = True
        if board[SIZE - 1][c] == "B":
            board[SIZE - 1][c] = "BK"
            promoted = True
    return promoted


def has_pieces(board, player):
    pieces = (player, player + "K")
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] in pieces:
                return True
    return False


def get_piece_captures(board, player, pos):
    """Returns list of valid capture destinations (er, ec) for piece at pos."""
    r, c = pos
    captures = []
    for dr in (-2, 2):
        for dc in (-2, 2):
            er, ec = r + dr, c + dc
            if 0 <= er < SIZE and 0 <= ec < SIZE:
                if capture_move(board, player, (r, c), (er, ec)):
                    captures.append((er, ec))
    return captures


def get_all_captures(board, player):
    """Returns all available capture moves as tuples: (start, end)."""
    captures = []
    pieces = (player, player + "K")
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] in pieces:
                for dest in get_piece_captures(board, player, (r, c)):
                    captures.append(((r, c), dest))
    return captures


def has_captures(board, player):
    """Returns True if the player has any available captures."""
    return len(get_all_captures(board, player)) > 0


def get_legal_moves(board, player):
    """Returns all legal moves for player. If captures are available,
    forced capture rule dictates that only captures are legal."""
    captures = get_all_captures(board, player)
    if captures:
        return captures

    moves = []
    pieces = (player, player + "K")
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] in pieces:
                start = (r, c)
                for dr in (-1, 1):
                    for dc in (-1, 1):
                        er, ec = r + dr, c + dc
                        if 0 <= er < SIZE and 0 <= ec < SIZE:
                            if simple_move(board, player, start, (er, ec)):
                                moves.append((start, (er, ec)))
    return moves


def has_legal_moves(board, player):
    """Returns True if the player has at least one legal move."""
    if has_captures(board, player):
        return True
    pieces = (player, player + "K")
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] in pieces:
                start = (r, c)
                for dr in (-1, 1):
                    for dc in (-1, 1):
                        er, ec = r + dr, c + dc
                        if 0 <= er < SIZE and 0 <= ec < SIZE:
                            if simple_move(board, player, start, (er, ec)):
                                return True
    return False

