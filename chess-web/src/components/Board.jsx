import React from 'react';

export default function Board({ board, selectedSquare, legalTargets, handleSquareClick }) {
  const ranks = [0, 1, 2, 3, 4, 5, 6, 7]; // Y axis
  const files = [0, 1, 2, 3, 4, 5, 6, 7]; // X axis

  const isSelected = (x, y) => selectedSquare && selectedSquare[0] === x && selectedSquare[1] === y;
  
  const isLegalTarget = (x, y) => {
    return legalTargets.some(target => target[0] === x && target[1] === y);
  };
  
  const isLastMove = (x, y) => {
    if (!board.lastMove) return false;
    const [fromStr, toStr] = board.lastMove;
    const fx = fromStr.charCodeAt(0) - 'a'.charCodeAt(0);
    const fy = 8 - parseInt(fromStr[1]);
    const tx = toStr.charCodeAt(0) - 'a'.charCodeAt(0);
    const ty = 8 - parseInt(toStr[1]);
    return (fx === x && fy === y) || (tx === x && ty === y);
  };

  return (
    <div className="board-container">
      <div className="chess-board">
        {ranks.map(y => 
          files.map(x => {
             const isDark = (x + y) % 2 === 1;
             const bgClass = isDark ? "black" : "white";
             const piece = board.grid[y][x];

             let pieceImg = null;
             if (piece) {
                const symbol = board.getPieceSymbol(piece);
                const prefix = piece.color === 'white' ? 'w' : 'b';
                pieceImg = prefix + symbol.toLowerCase() + ".png";
             }

             return (
                <div 
                  key={`${x}-${y}`} 
                  className={`board-square ${bgClass}`}
                  onClick={() => handleSquareClick(x, y)}
                >
                   {isSelected(x, y) && <div className="overlay-selected"></div>}
                   {isLastMove(x, y) && !isSelected(x, y) && <div className="overlay-last-move"></div>}
                   
                   {pieceImg && (
                      <img src={`/assets/${pieceImg}`} className="chess-piece" alt="" draggable="false" />
                   )}
                   
                   {isLegalTarget(x, y) && <div className="valid-move-circle"></div>}
                </div>
             );
          })
        )}
      </div>
    </div>
  );
}
