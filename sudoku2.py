#!/usr/bin/env python3
"""Sudoku solver & generator — backtracking + constraint propagation."""
import sys, random

def solve(board):
    empty = find_empty(board)
    if not empty: return True
    r, c = empty
    for n in range(1, 10):
        if valid(board, r, c, n):
            board[r][c] = n
            if solve(board): return True
            board[r][c] = 0
    return False

def find_empty(board):
    best, best_count = None, 10
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                count = sum(1 for n in range(1,10) if valid(board, r, c, n))
                if count < best_count: best, best_count = (r,c), count
    return best

def valid(board, r, c, n):
    if n in board[r]: return False
    if n in [board[i][c] for i in range(9)]: return False
    br, bc = 3*(r//3), 3*(c//3)
    for i in range(br, br+3):
        for j in range(bc, bc+3):
            if board[i][j] == n: return False
    return True

def generate(clues=30):
    board = [[0]*9 for _ in range(9)]
    for _ in range(11):
        r, c, n = random.randint(0,8), random.randint(0,8), random.randint(1,9)
        if board[r][c] == 0 and valid(board, r, c, n): board[r][c] = n
    solve(board)
    cells = [(r,c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    for r,c in cells[:81-clues]: board[r][c] = 0
    return board

def display(board):
    for r in range(9):
        if r % 3 == 0 and r > 0: print("------+-------+------")
        row = ""
        for c in range(9):
            if c % 3 == 0 and c > 0: row += "| "
            row += (str(board[r][c]) if board[r][c] else ".") + " "
        print(row)

def cli():
    if len(sys.argv) > 1 and sys.argv[1] == "generate":
        clues = int(sys.argv[2]) if len(sys.argv)>2 else 30
        display(generate(clues))
    elif len(sys.argv) > 1 and sys.argv[1] == "solve":
        board = []
        print("Enter 9 rows (use 0 for empty):"); 
        for line in sys.stdin:
            row = [int(c) for c in line.strip().replace("."," ").replace(","," ").split()]
            board.append(row)
            if len(board) == 9: break
        if solve(board): display(board)
        else: print("No solution")
    else:
        b = generate(28)
        print("Puzzle:"); display(b)
        solve(b)
        print("
Solution:"); display(b)

if __name__ == "__main__": cli()
