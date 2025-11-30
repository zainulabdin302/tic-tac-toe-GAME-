import tkinter as tk                                #Imports the Tkinter GUI library
import random
import time
from tkinter import messagebox                       #Imports the pop-up message box for showing win/tie notifications.

# -----------------------------
# Global Variables
# -----------------------------
current_player = "X"
board = [""] * 9                                      #Creates a list of 9 empty strings
game_over = False                                     #Indicates whether game has ended or not.
ai_mode = True                                        #Default mode 
difficulty = "Easy"   # Default difficulty


# -----------------------------
# UI Animations
# -----------------------------
def animate_button(btn):
    """Simple flash animation"""
    original_color = btn.cget("bg")
    btn.config(bg="yellow")
    btn.update()
    time.sleep(0.20)
    btn.config(bg=original_color)


# -----------------------------
# Winning Logic
# -----------------------------
def check_winner():
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a, b, c in wins:
        if board[a] != "" and board[a] == board[b] == board[c]:      
            return board[a]                                          #Checks each winning pattern
    if "" not in board:
        return "Tie"
    return None


# -----------------------------
# AI Difficulty Modes
# -----------------------------

def easy_ai():
    """AI picks random empty spot"""
    empty = [i for i in range(9) if board[i] == ""]                 #uninformed search
    return random.choice(empty)                                  #s a type of search strategy in AI
                                                           #where the algorithm explores the search space without any knowledge of the goal’s location or how close a state is to the goal

def medium_ai():
    """AI tries to win; if not, random"""
    # Try to win
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            if check_winner() == "O":
                board[i] = ""
                return i
            board[i] = ""

    # Otherwise random
    return easy_ai()

                                                       
def minimax(board_state, depth, maximizing):          #MINIMAX ALGORITHM
    """Hard AI using minimax algorithm"""             #adversial search 
    result = check_winner()
    if result == "O": return 1
    if result == "X": return -1
    if result == "Tie": return 0

    if maximizing:
        best_score = -999
        for i in range(9):
            if board_state[i] == "":
                board_state[i] = "O"
                score = minimax(board_state, depth+1, False)
                board_state[i] = ""
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = 999
        for i in range(9):
            if board_state[i] == "":
                board_state[i] = "X"
                score = minimax(board_state, depth+1, True)
                board_state[i] = ""
                best_score = min(best_score, score)
        return best_score


def hard_ai():
    best_score = -999
    best_move = None
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = ""
            if score > best_score:
                best_score = score
                best_move = i
    return best_move


# -----------------------------
# Button Click Handler
# -----------------------------
def on_click(index):
    global current_player, game_over

    if game_over or board[index] != "":
        return

    button = buttons[index]
    animate_button(button)

    board[index] = current_player
    button.config(text=current_player)

    # Check result
    winner = check_winner()
    if winner:
        end_game(winner)
        return

    # Switch player
    if ai_mode:
        current_player = "O"
        window.after(300, ai_turn)
    else:
        current_player = "O" if current_player == "X" else "X"


# -----------------------------
# AI Turn
# -----------------------------
def ai_turn():
    global current_player, game_over

    if game_over:
        return

    if difficulty == "Easy":
        move = easy_ai()
    elif difficulty == "Medium":
        move = medium_ai()
    else:
        move = hard_ai()

    animate_button(buttons[move])
    board[move] = "O"
    buttons[move].config(text="O")

    winner = check_winner()
    if winner:
        end_game(winner)
        return

    current_player = "X"


# -----------------------------
# End Game
# -----------------------------
def end_game(winner):
    global game_over
    game_over = True
    if winner == "Tie":
        messagebox.showinfo("Game Over", "It's a tie!")
    else:
        messagebox.showinfo("Game Over", f"{winner} wins!")


# -----------------------------
# Reset Game
# -----------------------------
def reset_game():
    global board, current_player, game_over
    board = [""] * 9
    current_player = "X"
    game_over = False
    for b in buttons:
        b.config(text="")


# -----------------------------
# Difficulty Selection
# -----------------------------
def set_difficulty(level):
    global difficulty
    difficulty = level
    messagebox.showinfo("Difficulty Set", f"AI Difficulty: {level}")


# -----------------------------
# Mode Selection (PvP / AI)
# -----------------------------
def set_mode(pvp):
    global ai_mode
    ai_mode = not pvp
    if pvp:
        messagebox.showinfo("Mode", "Player vs Player Enabled")
    else:
        messagebox.showinfo("Mode", "Player vs AI Enabled")


# -----------------------------
# GUI Setup
# -----------------------------
window = tk.Tk()
window.title("Tic Tac Toe Enhanced")
window.config(bg="#222")

frame = tk.Frame(window, bg="#222")
frame.pack(pady=20)

buttons = []
for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 32),
                    width=4, height=2,
                    bg="#444", fg="white",
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

# Controls
control_frame = tk.Frame(window, bg="#222")
control_frame.pack()

tk.Button(control_frame, text="Restart", font=("Arial", 14),
          command=reset_game, bg="orange").grid(row=0, column=0, padx=10)

tk.Button(control_frame, text="PvP Mode", font=("Arial", 14),
          command=lambda: set_mode(True), bg="lightblue").grid(row=0, column=1, padx=10)

tk.Button(control_frame, text="AI Mode", font=("Arial", 14),
          command=lambda: set_mode(False), bg="lightgreen").grid(row=0, column=2, padx=10)

# Difficulty Buttons
tk.Button(control_frame, text="Easy", font=("Arial", 12),
          command=lambda: set_difficulty("Easy")).grid(row=1, column=0)

tk.Button(control_frame, text="Medium", font=("Arial", 12),
          command=lambda: set_difficulty("Medium")).grid(row=1, column=1)

tk.Button(control_frame, text="Hard", font=("Arial", 12),
          command=lambda: set_difficulty("Hard")).grid(row=1, column=2)

window.mainloop()
