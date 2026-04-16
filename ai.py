import copy

# Basic piece values for evaluation
piece_values = {
    "P": 1, "N": 3, "B": 3, "R": 5, "Q": 9, "K": 100,
    "p": -1, "n": -3, "b": -3, "r": -5, "q": -9, "k": -100
}

def evaluate_board(symbol_board):
    """
    Evaluate board score from White's perspective.
    +ve = advantage for White, -ve = advantage for Black.
    """
    score = 0
    for row in symbol_board:
        for piece in row:
            if piece:
                score += piece_values.get(piece, 0)
    return score

def get_all_moves(board_obj, color):
    """
    Generate all legal moves for a given color.
    Each move is a tuple: (from_square, to_square)
    """
    moves = []
    for y in range(8):
        for x in range(8):
            piece = board_obj.grid[y][x]
            if piece and piece.color == color:
                from_square = chr(x + ord('a')) + str(8 - y)
                legal_moves = piece.get_legal_moves(x, y, board_obj.to_symbol_board())
                for (nx, ny) in legal_moves:
                    to_square = chr(nx + ord('a')) + str(8 - ny)
                    moves.append((from_square, to_square))
    return moves

def minimax(board_obj, depth, is_maximizing):
    """
    Minimax algorithm with depth control.
    Returns a tuple: (score, best_move)
    best_move is also a tuple: (from_square, to_square)
    """
    if depth == 0:
        return evaluate_board(board_obj.to_symbol_board()), None

    color = "white" if is_maximizing else "black"
    all_moves = get_all_moves(board_obj, color)

    if not all_moves:
        # No legal moves
        return evaluate_board(board_obj.to_symbol_board()), None

    best_move = None
    best_score = float("-inf") if is_maximizing else float("inf")

    for move in all_moves:
        # Deep copy for safe simulation
        board_copy = copy.deepcopy(board_obj)
        success = board_copy.move_piece(move[0], move[1], verbose=False)

        if not success:
            continue  # Skip illegal move just in case

        score, _ = minimax(board_copy, depth - 1, not is_maximizing)

        if is_maximizing:
            if score > best_score:
                best_score = score
                best_move = move
        else:
            if score < best_score:
                best_score = score
                best_move = move

    return best_score, best_move
