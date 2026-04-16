import { Pawn, Knight, Bishop, Rook, Queen, King } from './pieces.js';

export class ChessBoard {
    constructor(grid = null, lastMove = null) {
        this.grid = grid ? grid : this.createStartingPosition();
        this.lastMove = lastMove;
    }

    createStartingPosition() {
        const board = Array(8).fill(null).map(() => Array(8).fill(null));

        const placement = [
            [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook],
            Array(8).fill(Pawn)
        ];

        for (let x = 0; x < 8; x++) {
            board[0][x] = new placement[0][x]('black');
            board[1][x] = new placement[1][x]('black');
            board[6][x] = new placement[1][x]('white');
            board[7][x] = new placement[0][x]('white');
        }

        return board;
    }

    getPieceSymbol(piece) {
        if (piece instanceof Pawn) return piece.color === "black" ? "p" : "P";
        if (piece instanceof Knight) return piece.color === "black" ? "n" : "N";
        if (piece instanceof Bishop) return piece.color === "black" ? "b" : "B";
        if (piece instanceof Rook) return piece.color === "black" ? "r" : "R";
        if (piece instanceof Queen) return piece.color === "black" ? "q" : "Q";
        if (piece instanceof King) return piece.color === "black" ? "k" : "K";
        return "";
    }

    chessToIndex(square) {
        if (square.length !== 2 || square[0] < 'a' || square[0] > 'h' || square[1] < '1' || square[1] > '8') {
            throw new Error("Invalid square notation.");
        }
        const col = square.charCodeAt(0) - 'a'.charCodeAt(0);
        const row = 8 - parseInt(square[1]);
        return [col, row];
    }

    toSymbolBoard() {
        const simpleBoard = Array(8).fill(null).map(() => Array(8).fill(""));
        for (let y = 0; y < 8; y++) {
            for (let x = 0; x < 8; x++) {
                const piece = this.grid[y][x];
                if (piece) {
                    simpleBoard[y][x] = this.getPieceSymbol(piece);
                }
            }
        }
        return simpleBoard;
    }

    movePiece(fromPos, toPos, verbose = true) {
        const [fx, fy] = this.chessToIndex(fromPos);
        const [tx, ty] = this.chessToIndex(toPos);

        const piece = this.grid[fy][fx];
        if (!piece) {
            if (verbose) console.log("No piece at", fromPos);
            return false;
        }

        const legalMoves = piece.getLegalMoves(fx, fy, this.toSymbolBoard());
        
        const isLegal = legalMoves.some(move => move[0] === tx && move[1] === ty);

        if (isLegal) {
            this.grid[ty][tx] = piece;
            this.grid[fy][fx] = null;
            this.lastMove = [fromPos, toPos];
            if (verbose) console.log(`Moved piece from ${fromPos} to ${toPos}`);
            return true;
        } else {
            if (verbose) console.log("Illegal move");
            return false;
        }
    }

    isInCheck(color) {
        let kingPos = null;
        for (let y = 0; y < 8; y++) {
            for (let x = 0; x < 8; x++) {
                const piece = this.grid[y][x];
                if (piece && piece.color === color && piece instanceof King) {
                    kingPos = [x, y];
                    break;
                }
            }
            if (kingPos) break;
        }

        if (!kingPos) return false;

        const enemyColor = color === "black" ? "white" : "black";
        for (let y = 0; y < 8; y++) {
            for (let x = 0; x < 8; x++) {
                const piece = this.grid[y][x];
                if (piece && piece.color === enemyColor) {
                    const moves = piece.getLegalMoves(x, y, this.toSymbolBoard());
                    if (moves.some(m => m[0] === kingPos[0] && m[1] === kingPos[1])) {
                        return true;
                    }
                }
            }
        }
        return false;
    }
    
    clone() {
        const newGrid = Array(8).fill(null).map(() => Array(8).fill(null));
        for (let y = 0; y < 8; y++) {
            for (let x = 0; x < 8; x++) {
                const piece = this.grid[y][x];
                if (piece) {
                    newGrid[y][x] = new piece.constructor(piece.color);
                }
            }
        }
        const newLastMove = this.lastMove ? [...this.lastMove] : null;
        return new ChessBoard(newGrid, newLastMove);
    }

    hasLegalMoves(color) {
        for (let y = 0; y < 8; y++) {
            for (let x = 0; x < 8; x++) {
                const piece = this.grid[y][x];
                if (piece && piece.color === color) {
                    const moves = piece.getLegalMoves(x, y, this.toSymbolBoard());
                    for (const [tx, ty] of moves) {
                        const boardCopy = this.clone();
                        const fromSq = String.fromCharCode('a'.charCodeAt(0) + x) + (8 - y);
                        const toSq = String.fromCharCode('a'.charCodeAt(0) + tx) + (8 - ty);
                        
                        if (boardCopy.movePiece(fromSq, toSq, false)) {
                            if (!boardCopy.isInCheck(color)) {
                                return true;
                            }
                        }
                    }
                }
            }
        }
        return false;
    }

    getGameState(color) {
        // Must find legal move that also escapes check constraint
        let legalMoveAvailable = false;
        
        for (let y = 0; y < 8; y++) {
            for (let x = 0; x < 8; x++) {
                const piece = this.grid[y][x];
                if (piece && piece.color === color) {
                    const moves = piece.getLegalMoves(x, y, this.toSymbolBoard());
                    for (const [tx, ty] of moves) {
                        const boardCopy = this.clone();
                        const fromSq = String.fromCharCode('a'.charCodeAt(0) + x) + (8 - y);
                        const toSq = String.fromCharCode('a'.charCodeAt(0) + tx) + (8 - ty);
                        
                        // Try move. If successful and doesn't result in check, then legal move exists.
                        if (boardCopy.movePiece(fromSq, toSq, false)) {
                            if (!boardCopy.isInCheck(color)) {
                                legalMoveAvailable = true;
                                break;
                            }
                        }
                    }
                }
                if (legalMoveAvailable) break;
            }
            if (legalMoveAvailable) break;
        }

        if (this.isInCheck(color)) {
            if (!legalMoveAvailable) return "checkmate";
            return "check";
        } else if (!legalMoveAvailable) {
            return "stalemate";
        }
        return "normal";
    }
}
