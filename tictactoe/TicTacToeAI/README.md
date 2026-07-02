# Unbeatable Tic-Tac-Toe AI

A modern, highly-polished Tic-Tac-Toe web application built with **Python** and **Streamlit**. It features an unbeatable AI powered by the **Minimax Algorithm** with **Alpha-Beta Pruning**.

## Features

- 👤 **Human vs AI Mode**: Test your skills against an unbeatable machine.
- 🧠 **Minimax Algorithm**: Core algorithm that explores all possible board states.
- ⚡ **Alpha-Beta Pruning**: Optimizational technique that reduces search complexity.
- 🎨 **Glassmorphism Theme**: Sleek, modern dark UI designed with curated neon accents.
- 📊 **Real-time Scoreboard**: Tracks player wins, AI wins, and draws across games.
- ⏳ **AI Thinking Animation**: Simulates realistic AI deliberation for a natural feel.
- 🌟 **Winning Path Highlight**: Visually highlights the winning line with distinct icons and custom states.
- 🔄 **Quick Game / Score Reset**: Instant restart controls for endless play.

## File Structure

```text
TicTacToeAI/
├── app.py           # Streamlit UI & Application Controller
├── game.py          # Tic-Tac-Toe State Manager
├── minimax.py       # AI decision-making logic
├── utils.py         # Styling templates and UI helper functions
├── requirements.txt # Project dependencies
└── README.md        # Project Documentation
```

## How It Works

### Minimax Algorithm
The AI uses a recursive backtracking algorithm that builds a decision tree of all future board positions:
- **AI Turn (Maximizer)**: Aims to maximize the board evaluation score.
- **Human Turn (Minimizer)**: Aims to minimize the board evaluation score.

### Alpha-Beta Pruning
To optimize performance, Alpha-Beta pruning keeps track of two values:
- `alpha`: The best choice found so far for the maximizer.
- `beta`: The best choice found so far for the minimizer.

If the algorithm determines that a branch cannot yield a better outcome than the current alpha or beta bounds, it prunes the remaining options, saving substantial computation cycles and ensuring instantaneous moves.

## Installation & Running

1. **Clone or navigate** to the project directory:
   ```bash
   cd TicTacToeAI
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

4. **Open the browser** at `http://localhost:8501`.
