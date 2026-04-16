

class Piece:
    def __init__(self, color):
        self.color = color  # 'white' or 'black'

    def get_legal_moves(self, x, y, board):
        return []

class Pawn(Piece):
    def get_legal_moves(self, x, y, board):
        moves = []
        direction = -1 if self.color == 'white' else 1
        start_row = 6 if self.color == 'white' else 1

        # Move forward
        if 0 <= y + direction < 8 and board[y + direction][x] == "":
            moves.append((x, y + direction))

            # First move: two steps forward
            if y == start_row and board[y + 2 * direction][x] == "":
                moves.append((x, y + 2 * direction))

        # Captures
        for dx in [-1, 1]:
            nx, ny = x + dx, y + direction
            if 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] != "" and board[ny][nx].isupper() != (self.color == "white"):
                    moves.append((nx, ny))

        return moves

class Knight(Piece):
    def get_legal_moves(self, x, y, board):
        moves = []
        knight_moves = [
            (x+2, y+1), (x+2, y-1), (x-2, y+1), (x-2, y-1),
            (x+1, y+2), (x+1, y-2), (x-1, y+2), (x-1, y-2)
        ]
        for nx, ny in knight_moves:
            if 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] == "" or board[ny][nx].isupper() != (self.color == "white"):
                    moves.append((nx, ny))
        return moves

class Bishop(Piece):
    def get_legal_moves(self, x, y, board):
        moves = []
        directions = [(1,1), (1,-1), (-1,1), (-1,-1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            while 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] == "":
                    moves.append((nx, ny))
                else:
                    if board[ny][nx].isupper() != (self.color == "white"):
                        moves.append((nx, ny))
                    break
                nx += dx
                ny += dy
        return moves

class Rook(Piece):
    def get_legal_moves(self, x, y, board):
        moves = []
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            while 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] == "":
                    moves.append((nx, ny))
                else:
                    if board[ny][nx].isupper() != (self.color == "white"):
                        moves.append((nx, ny))
                    break
                nx += dx
                ny += dy
        return moves

class Queen(Piece):
    def get_legal_moves(self, x, y, board):
        moves = []
        directions = [(1,0), (-1,0), (0,1), (0,-1), (1,1), (1,-1), (-1,1), (-1,-1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            while 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] == "":
                    moves.append((nx, ny))
                else:
                    if board[ny][nx].isupper() != (self.color == "white"):
                        moves.append((nx, ny))
                    break
                nx += dx
                ny += dy
        return moves

class King(Piece):
    def get_legal_moves(self, x, y, board):
        moves = []
        directions = [(1,0), (-1,0), (0,1), (0,-1), (1,1), (1,-1), (-1,1), (-1,-1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] == "" or board[ny][nx].isupper() != (self.color == "white"):
                    moves.append((nx, ny))
        return moves
