# SmartChess AI ♟️

A beautifully designed, dual-platform Chess experience that features a custom-built Minimax AI engine and comprehensive piece validation logic. What started as a native Python Pygame application has been fully architected into a modern, Vercel-ready React web application!

## ✨ Features

- **Custom Minimax AI Engine:** Play immediately against an intelligent opponent that calculates optimal moves dynamically using a depth-based search algorithm with piece-value evaluation logic.
- **Dual Platforms:** 
  - 🖥️ **Pygame Desktop App**: A seamless native desktop client.
  - 🌐 **React Web App**: A completely ported native browser experience optimized for high-performance UI components powered by Vite.
- **Robust Rule Engine:** Natively written logic engine supporting rigid checkmate, stalemate, illegal moves filtering, and self-check avoidance logic.
- **Modern "Warm Wood + Dark" UI:** An aesthetically rich, modern dark interface complementing smooth piece renders and subtle CSS animations (like pulsating glow buttons and valid piece indicators).
- **Move History Tracker:** Track the exact notation of both White and Black sequences in an isolated sidebar display.

---

## 🚀 Getting Started

### 🌐 1. Running the Web Version (Recommended)

The Web application is completely independent of the Python environment, built on React, and ready to deploy effortlessly on Vercel.

**Prerequisites:**
- [Node.js](https://nodejs.org/en/) (v20+ recommended)

**Installation:**
```bash
cd chess-web
npm install
npm run dev
```
Open your browser and navigate to `http://localhost:5173/` (or the port specified in your console) to play.

---

### 🖥️ 2. Running the Python Desktop Version

If you prefer the original standalone Python execution via Pygame.

**Prerequisites:**
- [Python 3.x](https://www.python.org/downloads/)
- Pygame (`pip install pygame`)

**Execution:**
```bash
python gui.py
```

---

## 🛠️ Tech Stack & Architecture

- **React & Vite:** Modular frontend hierarchy featuring CSS-Grid implementations and scalable components (`ChessGame.jsx`, `Board.jsx`).
- **Python / Pygame:** Highly modular OOP backend featuring decoupled class files (`pieces.py`, `ai.py`, `chessBoard.py`).
- **Algorithm Design:** Implements recursive simulated deep copies to calculate the most advantageous mathematical outcome via tree nodes.

## 🤝 Roadmap and Future Features

- Enable varying AI difficulty levels based on depth adjustment.
- Add sound effects for captures, checks, and game endings.
- Castling and En-passant support additions to the move generator.
