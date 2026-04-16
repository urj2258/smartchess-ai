export class Piece {
    constructor(color) {
        this.color = color;
    }
    getLegalMoves(x, y, board) { return []; }
}

export class Pawn extends Piece {
    getLegalMoves(x, y, board) {
        const moves = [];
        const direction = this.color === 'white' ? -1 : 1;
        const startRow = this.color === 'white' ? 6 : 1;

        if (y + direction >= 0 && y + direction < 8 && board[y + direction][x] === "") {
            moves.push([x, y + direction]);
            if (y === startRow && board[y + 2 * direction][x] === "") {
                moves.push([x, y + 2 * direction]);
            }
        }

        for (const dx of [-1, 1]) {
            const nx = x + dx;
            const ny = y + direction;
            if (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
                if (board[ny][nx] !== "") {
                    // Check case sensitivity for color. White symbols are uppercase, Black are lowercase.
                    const isWhitePiece = board[ny][nx] === board[ny][nx].toUpperCase();
                    if (isWhitePiece !== (this.color === "white")) {
                        moves.push([nx, ny]);
                    }
                }
            }
        }
        return moves;
    }
}

export class Knight extends Piece {
    getLegalMoves(x, y, board) {
        const moves = [];
        const knightMoves = [
            [2, 1], [2, -1], [-2, 1], [-2, -1],
            [1, 2], [1, -2], [-1, 2], [-1, -2]
        ];
        for (const [dx, dy] of knightMoves) {
            const nx = x + dx;
            const ny = y + dy;
            if (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
                if (board[ny][nx] === "") {
                    moves.push([nx, ny]);
                } else {
                    const isWhitePiece = board[ny][nx] === board[ny][nx].toUpperCase();
                    if (isWhitePiece !== (this.color === "white")) {
                        moves.push([nx, ny]);
                    }
                }
            }
        }
        return moves;
    }
}

export class Bishop extends Piece {
    getLegalMoves(x, y, board) {
        const moves = [];
        const directions = [[1, 1], [1, -1], [-1, 1], [-1, -1]];
        for (const [dx, dy] of directions) {
            let nx = x + dx;
            let ny = y + dy;
            while (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
                if (board[ny][nx] === "") {
                    moves.push([nx, ny]);
                } else {
                    const isWhitePiece = board[ny][nx] === board[ny][nx].toUpperCase();
                    if (isWhitePiece !== (this.color === "white")) {
                        moves.push([nx, ny]);
                    }
                    break;
                }
                nx += dx;
                ny += dy;
            }
        }
        return moves;
    }
}

export class Rook extends Piece {
    getLegalMoves(x, y, board) {
        const moves = [];
        const directions = [[1, 0], [-1, 0], [0, 1], [0, -1]];
        for (const [dx, dy] of directions) {
            let nx = x + dx;
            let ny = y + dy;
            while (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
                if (board[ny][nx] === "") {
                    moves.push([nx, ny]);
                } else {
                    const isWhitePiece = board[ny][nx] === board[ny][nx].toUpperCase();
                    if (isWhitePiece !== (this.color === "white")) {
                        moves.push([nx, ny]);
                    }
                    break;
                }
                nx += dx;
                ny += dy;
            }
        }
        return moves;
    }
}

export class Queen extends Piece {
    getLegalMoves(x, y, board) {
        const moves = [];
        const directions = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
        for (const [dx, dy] of directions) {
            let nx = x + dx;
            let ny = y + dy;
            while (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
                if (board[ny][nx] === "") {
                    moves.push([nx, ny]);
                } else {
                    const isWhitePiece = board[ny][nx] === board[ny][nx].toUpperCase();
                    if (isWhitePiece !== (this.color === "white")) {
                        moves.push([nx, ny]);
                    }
                    break;
                }
                nx += dx;
                ny += dy;
            }
        }
        return moves;
    }
}

export class King extends Piece {
    getLegalMoves(x, y, board) {
        const moves = [];
        const directions = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
        for (const [dx, dy] of directions) {
            const nx = x + dx;
            const ny = y + dy;
            if (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
                if (board[ny][nx] === "") {
                     moves.push([nx, ny]);
                } else {
                    const isWhitePiece = board[ny][nx] === board[ny][nx].toUpperCase();
                    if (isWhitePiece !== (this.color === "white")) {
                        moves.push([nx, ny]);
                    }
                }
            }
        }
        return moves;
    }
}
