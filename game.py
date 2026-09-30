from board import initial_board, move_piece, remove_captured_piece, SIZE
from rules import (
    simple_move,
    capture_move,
    promote_at,
    has_pieces,
    has_legal_moves,
    has_captures,
    get_piece_captures,
)


class Checkers:
    def __init__(self):
        self.board = initial_board()
        self.player = "R"

    def print_board(self):
        print("\n   " + " ".join(str(c) for c in range(SIZE)))
        for r, row in enumerate(self.board):
            print(f"{r}  " + " ".join(row))

    def run(self):
        print("Checkers — move format: sr sc er ec (or 'q' to quit)")
        while True:
            self.print_board()
            opponent = "B" if self.player == "R" else "R"
            if not has_pieces(self.board, self.player):
                print(f"\nGame over! {self.player} has no pieces left. {opponent} wins!")
                return
            if not has_legal_moves(self.board, self.player):
                print(f"\nGame over! {self.player} has no legal moves. {opponent} wins!")
                return

            print(f"Current Turn: {self.player}")
            raw = input(f"{self.player}> ").strip().lower().split()
            if raw == ["q"]:
                print(f"Game ended. {self.player} quit.")
                return
            if len(raw) != 4:
                print("Invalid input: Enter four coordinates (sr sc er ec).")
                continue
            try:
                sr, sc, er, ec = map(int, raw)
            except ValueError:
                print("Invalid input: Coordinates must be numbers.")
                continue
            if not all(0 <= x < SIZE for x in (sr, sc, er, ec)):
                print("Invalid move: Coordinates must be within board bounds (0-7).")
                continue
            if self.board[sr][sc] not in (self.player, self.player + "K"):
                print(f"Invalid piece: ({sr}, {sc}) is not a {self.player} piece.")
                continue

            start, end = (sr, sc), (er, ec)
            capture_available = has_captures(self.board, self.player)

            if capture_available:
                if not capture_move(self.board, self.player, start, end):
                    print("Invalid move: A capture is available; you must capture.")
                    continue

                mr, mc = (sr + er) // 2, (sc + ec) // 2
                move_piece(self.board, start, end)
                captured = remove_captured_piece(self.board, start, end)
                promoted = promote_at(self.board, end)

                feedback = f"{self.player} captured {captured} at ({mr}, {mc}) jumping from ({sr}, {sc}) to ({er}, {ec})."
                if promoted:
                    feedback += " Promoted to King!"
                print(feedback)

                # Check for multiple captures with the same piece
                current_pos = end
                while True:
                    further_captures = get_piece_captures(self.board, self.player, current_pos)
                    if not further_captures:
                        break
                    self.print_board()
                    print(f"Multiple capture available! Continue jumping with piece at ({current_pos[0]}, {current_pos[1]}).")
                    raw = input(f"{self.player}> ").strip().lower().split()
                    if raw == ["q"]:
                        print(f"Game ended. {self.player} quit.")
                        return
                    if len(raw) != 4:
                        print("Invalid input: Enter four coordinates (sr sc er ec).")
                        continue
                    try:
                        msr, msc, mer, mec = map(int, raw)
                    except ValueError:
                        print("Invalid input: Coordinates must be numbers.")
                        continue
                    if not all(0 <= x < SIZE for x in (msr, msc, mer, mec)):
                        print("Invalid move: Coordinates outside board bounds (0-7).")
                        continue
                    if (msr, msc) != current_pos:
                        print(f"Invalid piece: You must continue jumping with piece at ({current_pos[0]}, {current_pos[1]}).")
                        continue
                    if (mer, mec) not in further_captures:
                        print("Invalid move: That destination is not a legal capture.")
                        continue

                    mstart, mend = (msr, msc), (mer, mec)
                    mmr, mmc = (msr + mer) // 2, (msc + mec) // 2
                    move_piece(self.board, mstart, mend)
                    captured = remove_captured_piece(self.board, mstart, mend)
                    promoted = promote_at(self.board, mend)

                    feedback = f"{self.player} captured {captured} at ({mmr}, {mmc}) jumping from ({msr}, {msc}) to ({mer}, {mec})."
                    if promoted:
                        feedback += " Promoted to King!"
                    print(feedback)
                    current_pos = mend

            else:
                if simple_move(self.board, self.player, start, end):
                    move_piece(self.board, start, end)
                    promoted = promote_at(self.board, end)
                    feedback = f"{self.player} moved from ({sr}, {sc}) to ({er}, {ec})."
                    if promoted:
                        feedback += " Promoted to King!"
                    print(feedback)
                else:
                    print("Invalid move.")
                    continue

            self.player = "B" if self.player == "R" else "R"
