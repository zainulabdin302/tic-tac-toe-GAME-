🎮 Tic-Tac-Toe GAME (Python + Tkinter + AI)

A modern, interactive Tic Tac Toe game built using Python Tkinter, featuring:

✔ Player vs Player
✔ Player vs AI
✔ Three AI difficulty levels (Easy, Medium, Hard)
✔ Minimax Algorithm for unbeatable AI
✔ Button animations
✔ Clean GUI
✔ Reset, Mode, and Difficulty controls

🖥️ Features
✨ Gameplay Modes

Player vs Player (PvP) — Two humans take turns

Player vs AI (PvAI) — Human vs Computer

✨ AI Difficulty Levels
Difficulty	Type	Description
Easy	Uninformed Random	AI picks a random move
Medium	Heuristic + Random	AI tries to win; otherwise random
Hard	Adversarial Search	Uses Minimax algorithm for perfect play
✨ Visual Experience

Smooth button-click animations

Clean modern UI using Tkinter

Color-themed interface

Popup messages for win/tie

🧠 Algorithms Used
🔹 Easy Mode

Random move selection
👉 Uninformed Search

🔹 Medium Mode

Checks for winning moves, else random
👉 Heuristic + Uninformed Search

🔹 Hard Mode (AI)

Uses the Minimax Algorithm

Explores all possible game states

Human = Minimizing player

AI = Maximizing player

Returns score: +1 win, -1 loss, 0 tie
🚀 How to Run the Game
1. Install Python

Make sure Python 3.8+ is installed.

2. Clone the repository
git clone https://github.com/<your-username>/tic-tac-toe-GAME.git

3. Navigate into the folder
cd tic-tac-toe-GAME

4. Run the game
python3 game.py
