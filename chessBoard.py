import copy
from pieces import Pawn, Knight, Bishop, Rook, Queen, King

class ChessBoard:
    def __init__(self):
        self.grid = self.create_starting_position()
        self.last_move = None  # Optional: For GUI move highlighting

    def create_starting_position(self):
        board = [[None for _ in range(8)] for _ in range(8)]

        placement = [
            [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook],
            [Pawn] * 8
        ]

        for x in range(8):
            board[0][x] = placement[0][x]('black')
            board[1][x] = placement[1][x]('black')
            board[6][x] = placement[1][x]('white')
            board[7][x] = placement[0][x]('white')

        return board

    def print_board(self):
        for y in range(8):
            row = []
            for x in range(8):
                piece = self.grid[y][x]
                row.append(self.get_piece_symbol(piece) if piece else ".")
            print(" ".join(row))
        print("  a b c d e f g h")

    def get_piece_symbol(self, piece):
        symbols = {
            "Pawn": "P", "Knight": "N", "Bishop": "B",
            "Rook": "R", "Queen": "Q", "King": "K"
        }
        s = symbols[piece.__class__.__name__]
        return s.lower() if piece.color == "black" else s

    def move_piece(self, from_pos, to_pos, verbose=True):
        fx, fy = self.chess_to_index(from_pos)
        tx, ty = self.chess_to_index(to_pos)

        piece = self.grid[fy][fx]
        if piece is None:
            if verbose:
                print("No piece at", from_pos)
            return False

        legal_moves = piece.get_legal_moves(fx, fy, self.to_symbol_board())
        if (tx, ty) in legal_moves:
            self.grid[ty][tx] = piece
            self.grid[fy][fx] = None
            self.last_move = (from_pos, to_pos)  # For GUI tracking
            if verbose:
                print(f"Moved {piece.__class__.__name__} from {from_pos} to {to_pos}")
            return True
        else:
            if verbose:
                print("Illegal move")
            return False

    def chess_to_index(self, square):
        if len(square) != 2 or square[0] < 'a' or square[0] > 'h' or square[1] < '1' or square[1] > '8':
            raise ValueError("Invalid square notation.")
        col = ord(square[0]) - ord('a')
        row = 8 - int(square[1])
        return col, row

    def to_symbol_board(self):
        simple_board = [["" for _ in range(8)] for _ in range(8)]
        for y in range(8):
            for x in range(8):
                piece = self.grid[y][x]
                if piece:
                    simple_board[y][x] = self.get_piece_symbol(piece)
        return simple_board

    def is_in_check(self, color):
        king_pos = None
        for y in range(8):
            for x in range(8):
                piece = self.grid[y][x]
                if piece and piece.color == color and piece.__class__.__name__ == "King":
                    king_pos = (x, y)
                    break
            if king_pos:
                break

        if not king_pos:
            return False  # King not found (game should be over)

        enemy_color = "white" if color == "black" else "black"
        for y in range(8):
            for x in range(8):
                piece = self.grid[y][x]
                if piece and piece.color == enemy_color:
                    moves = piece.get_legal_moves(x, y, self.to_symbol_board())
                    if king_pos in moves:
                        return True
        return False

    def has_legal_moves(self, color):
        for y in range(8):
            for x in range(8):
                piece = self.grid[y][x]
                if piece and piece.color == color:
                    moves = piece.get_legal_moves(x, y, self.to_symbol_board())
                    for tx, ty in moves:
                        board_copy = copy.deepcopy(self)
                        from_sq = chr(x + ord('a')) + str(8 - y)
                        to_sq = chr(tx + ord('a')) + str(8 - ty)
                        if board_copy.move_piece(from_sq, to_sq, verbose=False):
                            if not board_copy.is_in_check(color):
                                return True
        return False

    def get_game_state(self, color):
        if self.is_in_check(color):
            if not self.has_legal_moves(color):
                return "checkmate"
            return "check"
        elif not self.has_legal_moves(color):
            return "stalemate"
        return "normal"
