import tkinter as tk
from tkinter import messagebox

def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]

    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    return None

def is_full(board):
    return all(cell != " " for row in board for cell in row)

def on_click(row, col):
    global turn
    if buttons[row][col]["text"] == " " and winner[0] is None:
        buttons[row][col]["text"] = players[turn]
        board[row][col] = players[turn]
        win = check_winner(board)

        if win:
            winner[0] = win
            messagebox.showinfo("Game Over", f"Player {win} wins!")
            return

        if is_full(board):
            messagebox.showinfo("Game Over", "It's a draw!")
            return

        turn = 1 - turn

def reset_game():
    global board, turn, winner
    board = [[" " for _ in range(3)] for _ in range(3)]
    turn = 0
    winner[0] = None
    for i in range(3):
        for j in range(3):
            buttons[i][j]["text"] = " "

root = tk.Tk()
root.title("Tic-Tac-Toe")

board = [[" " for _ in range(3)] for _ in range(3)]
players = ["X", "O"]
turn = 0
winner = [None]

buttons = [[None for _ in range(3)] for _ in range(3)]

frame = tk.Frame(root)
frame.pack()

for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(frame, text=" ", font=("Arial", 24), width=5, height=2, \
                                  command=lambda row=i, col=j: on_click(row, col))
        buttons[i][j].grid(row=i, column=j)

reset_button = tk.Button(root, text="Reset", font=("Arial", 14), command=reset_game)
reset_button.pack(pady=10)

root.mainloop()
