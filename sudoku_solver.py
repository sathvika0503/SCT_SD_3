import tkinter as tk
from tkinter import messagebox

def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False

    start_row = row - row % 3
    start_col = col - col % 3

    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False

    return True

def solve_sudoku(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num

                        if solve_sudoku(board):
                            return True

                        board[row][col] = 0
                return False
    return True

def get_board():
    board = []
    for i in range(9):
        row = []
        for j in range(9):
            value = cells[i][j].get()
            if value == "":
                row.append(0)
            elif value.isdigit() and 1 <= int(value) <= 9:
                row.append(int(value))
            else:
                messagebox.showerror("Invalid Input", "Enter numbers from 1 to 9 only.")
                return None
        board.append(row)
    return board

def display_board(board):
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0, tk.END)
            cells[i][j].insert(0, str(board[i][j]))

def solve():
    board = get_board()
    if board is None:
        return

    if solve_sudoku(board):
        display_board(board)
        messagebox.showinfo("Solved", "Sudoku solved successfully!")
    else:
        messagebox.showerror("No Solution", "This Sudoku puzzle has no solution.")

def clear():
    for i in range(9):
        for j in range(9):
            cells[i][j].delete(0, tk.END)

def load_sample():
    sample = [
        [5,3,0,0,7,0,0,0,0],
        [6,0,0,1,9,5,0,0,0],
        [0,9,8,0,0,0,0,6,0],
        [8,0,0,0,6,0,0,0,3],
        [4,0,0,8,0,3,0,0,1],
        [7,0,0,0,2,0,0,0,6],
        [0,6,0,0,0,0,2,8,0],
        [0,0,0,4,1,9,0,0,5],
        [0,0,0,0,8,0,0,7,9]
    ]
    display_board(sample)

root = tk.Tk()
root.title("Sudoku Solver")
root.geometry("520x600")

title = tk.Label(root, text="Sudoku Solver", font=("Arial", 22, "bold"))
title.pack(pady=15)

frame = tk.Frame(root)
frame.pack()

cells = []

for i in range(9):
    row = []
    for j in range(9):
        cell = tk.Entry(frame, width=3, font=("Arial", 18), justify="center")
        cell.grid(row=i, column=j, padx=3, pady=3, ipady=5)
        row.append(cell)
    cells.append(row)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

tk.Button(button_frame, text="Load Sample", command=load_sample, font=("Arial", 12)).grid(row=0, column=0, padx=8)
tk.Button(button_frame, text="Solve", command=solve, font=("Arial", 12)).grid(row=0, column=1, padx=8)
tk.Button(button_frame, text="Clear", command=clear, font=("Arial", 12)).grid(row=0, column=2, padx=8)

root.mainloop()