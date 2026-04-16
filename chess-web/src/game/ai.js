

const pieceValues = {
    "P": 1, "N": 3, "B": 3, "R": 5, "Q": 9, "K": 100,
    "p": -1, "n": -3, "b": -3, "r": -5, "q": -9, "k": -100
};

export function evaluateBoardState(symbolBoard) {
    let score = 0;
    for (const row of symbolBoard) {
        for (const piece of row) {
            if (piece) {
                score += pieceValues[piece] || 0;
            }
        }
    }
    return score;
}

export function getAllLegalMoves(boardObj, color) {
    const moves = [];
    for (let y = 0; y < 8; y++) {
        for (let x = 0; x < 8; x++) {
            const piece = boardObj.grid[y][x];
            if (piece && piece.color === color) {
                const fromSquare = String.fromCharCode(x + 'a'.charCodeAt(0)) + (8 - y);
                const pseudoLegalMoves = piece.getLegalMoves(x, y, boardObj.toSymbolBoard());
                
                // Filter pseudo legal moves to ensure they don't result in self-check
                for (const [nx, ny] of pseudoLegalMoves) {
                    const toSquare = String.fromCharCode(nx + 'a'.charCodeAt(0)) + (8 - ny);
                    
                    const boardCopy = boardObj.clone();
                    if (boardCopy.movePiece(fromSquare, toSquare, false)) {
                        if (!boardCopy.isInCheck(color)) {
                            moves.push([fromSquare, toSquare]);
                        }
                    }
                }
            }
        }
    }
    return moves;
}

export function minimax(boardObj, depth, isMaximizing) {
    if (depth === 0) {
        return [evaluateBoardState(boardObj.toSymbolBoard()), null];
    }

    const color = isMaximizing ? "white" : "black";
    const allMoves = getAllLegalMoves(boardObj, color);

    // If no moves available, could be checkmate or stalemate
    if (allMoves.length === 0) {
        // High penalty for checkmate logic handling
        if (boardObj.isInCheck(color)) {
            return isMaximizing ? [-Infinity, null] : [Infinity, null];
        }
        // Stalemate
        return [0, null];
    }

    let bestMove = null;
    let bestScore = isMaximizing ? -Infinity : Infinity;

    for (const move of allMoves) {
        const boardCopy = boardObj.clone();
        boardCopy.movePiece(move[0], move[1], false);

        const [score, _] = minimax(boardCopy, depth - 1, !isMaximizing);

        if (isMaximizing) {
            if (score > bestScore) {
                bestScore = score;
                bestMove = move;
            }
        } else {
            if (score < bestScore) {
                bestScore = score;
                bestMove = move;
            }
        }
    }

    return [bestScore, bestMove];
}
