import React, { useState, useEffect, useRef } from 'react';
import { ChessBoard } from '../game/chessBoard';
import { minimax } from '../game/ai';
import Board from './Board';

export default function ChessGame() {
    const [board, setBoard] = useState(() => new ChessBoard());
    const [history, setHistory] = useState([new ChessBoard()]);
    const [moveWhite, setMoveWhite] = useState([]);
    const [moveBlack, setMoveBlack] = useState([]);
    
    const [currentPlayer, setCurrentPlayer] = useState("white");
    const [selectedSquare, setSelectedSquare] = useState(null);
    const [legalTargets, setLegalTargets] = useState([]);
    
    const [gameOver, setGameOver] = useState(false);
    const [gameMsg, setGameMsg] = useState("");

    const movesEndRef = useRef(null);

    // Auto-scroll moves history
    useEffect(() => {
        movesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [moveWhite, moveBlack]);

    // AI Turn computation loop
    useEffect(() => {
        if (currentPlayer === "black" && !gameOver) {
            // Tiny timeout allows UI to render player's move cleanly before AI takes full execution thread
            const timer = setTimeout(() => {
                makeAiMove();
            }, 50); 
            return () => clearTimeout(timer);
        }
    }, [currentPlayer, gameOver]);

    const makeAiMove = () => {
        const [_, bestMove] = minimax(board, 2, false);
        if (bestMove) {
            const [fromSq, toSq] = bestMove;
            const newBoard = board.clone();
            newBoard.movePiece(fromSq, toSq, false);
            
            const newMoveBlack = [...moveBlack, `${fromSq}→${toSq}`];
            
            setBoard(newBoard);
            setMoveBlack(newMoveBlack);
            setHistory([...history, newBoard.clone()]);
            
            const state = newBoard.getGameState("white");
            if (state === "checkmate") {
                setGameMsg("Checkmate – AI Wins!");
                setGameOver(true);
            } else if (state === "stalemate") {
                setGameMsg("Stalemate – It's a draw.");
                setGameOver(true);
            }
            setCurrentPlayer("white");
        } else {
             // Failsafe stalemate if AI algorithm yields no moves.
             setGameMsg("Stalemate – No legal moves.");
             setGameOver(true);
        }
    };

    const handleRestart = () => {
        const resetBoard = new ChessBoard();
        setBoard(resetBoard);
        setHistory([resetBoard.clone()]);
        setMoveWhite([]);
        setMoveBlack([]);
        setCurrentPlayer("white");
        setSelectedSquare(null);
        setLegalTargets([]);
        setGameOver(false);
        setGameMsg("");
    };

    const handleUndo = () => {
        if (history.length > 1) {
            // Need to drop 2 states if it's the player's turn to revert both AI and our last moves
            let popCount = currentPlayer === "white" ? 2 : 1;
            if (history.length <= popCount) return handleRestart();

            const newHistory = history.slice(0, history.length - popCount);
            const revertedBoard = newHistory[newHistory.length - 1];

            const newMoveW = moveWhite.slice(0, moveWhite.length - (popCount === 2 || (popCount === 1 && currentPlayer === "black") ? 1 : 0));
            const newMoveB = moveBlack.slice(0, moveBlack.length - (popCount === 2 ? 1 : 0));

            setBoard(revertedBoard.clone());
            setHistory(newHistory);
            setMoveWhite(newMoveW);
            setMoveBlack(newMoveB);
            setCurrentPlayer("white");
            setSelectedSquare(null);
            setLegalTargets([]);
            setGameOver(false);
            setGameMsg("");
        }
    };

    const handleSquareClick = (x, y) => {
        if (gameOver || currentPlayer !== "white") return;

        if (selectedSquare) {
            const fromSq = String.fromCharCode('a'.charCodeAt(0) + selectedSquare[0]) + (8 - selectedSquare[1]);
            const toSq = String.fromCharCode('a'.charCodeAt(0) + x) + (8 - y);
            
            // Check if user clicked a valid legal move target
            const isLegalTarget = legalTargets.some(t => t[0] === x && t[1] === y);

            if (isLegalTarget) {
                const newBoard = board.clone();
                newBoard.movePiece(fromSq, toSq, false);
                
                setSelectedSquare(null);
                setLegalTargets([]);

                setBoard(newBoard);
                setMoveWhite([...moveWhite, `${fromSq}→${toSq}`]);
                setHistory([...history, newBoard.clone()]);

                const state = newBoard.getGameState("black");
                if (state === "checkmate") {
                    setGameMsg("Checkmate – You Win!");
                    setGameOver(true);
                } else if (state === "stalemate") {
                    setGameMsg("Stalemate – It's a draw.");
                    setGameOver(true);
                }
                setCurrentPlayer("black");
                return;
            }
        } 
        
        // If empty click or clicking another piece
        const piece = board.grid[y][x];
        if (piece && piece.color === "white") {
            setSelectedSquare([x, y]);
            
            // Generate legal moves protecting King
            const pseudo = piece.getLegalMoves(x, y, board.toSymbolBoard());
            const strictlyLegal = [];
            const fromStr = String.fromCharCode('a'.charCodeAt(0) + x) + (8 - y);
            
            for(let [px, py] of pseudo) {
                 const toStr = String.fromCharCode('a'.charCodeAt(0) + px) + (8 - py);
                 const boardCopy = board.clone();
                 if (boardCopy.movePiece(fromStr, toStr, false)) {
                     if (!boardCopy.isInCheck("white")) {
                         strictlyLegal.push([px, py]);
                     }
                 }
            }
            setLegalTargets(strictlyLegal);
        } else {
            setSelectedSquare(null);
            setLegalTargets([]);
        }
    };

    return (
        <div className="chess-app">
            {/* Header */}
            <div className="app-header">
                <h1 className="app-title">SmartChess Web</h1>
                <div className="header-buttons">
                    <button className="btn" onClick={handleRestart}>Restart</button>
                    <button className="btn" onClick={handleUndo}>Undo</button>
                </div>
            </div>

            {/* Content Area */}
            <div className="main-content">
                <Board 
                   board={board} 
                   selectedSquare={selectedSquare} 
                   legalTargets={legalTargets} 
                   handleSquareClick={handleSquareClick}
                />
                
                {/* Right Panel */}
                <div className="right-panel">
                    <div className="panel-section-title">Game Info</div>
                    <div className="turn-indicator">
                        {currentPlayer === 'white' ? "White to Move" : "Black to Move"}
                    </div>
                    <div className="divider"></div>
                    
                    <div className="panel-section-title">Move History</div>
                    <div className="moves-header">
                        <div className="move-num"></div>
                        <div className="move-white move-col-title">White</div>
                        <div className="move-black move-col-title">Black</div>
                    </div>
                    <div className="divider" style={{marginBottom: "10px"}}></div>

                    <div className="move-history">
                        {moveWhite.map((mw, i) => (
                            <div className="move-row" key={i}>
                                <div className="move-num">{i+1}.</div>
                                <div className="move-white">{mw}</div>
                                <div className="move-black">{moveBlack[i] || ""}</div>
                            </div>
                        ))}
                        <div ref={movesEndRef} />
                    </div>
                </div>
            </div>

            {gameOver && (
                <div className="game-over-modal">
                    <div className="game-over-text">{gameMsg}</div>
                </div>
            )}
        </div>
    );
}
