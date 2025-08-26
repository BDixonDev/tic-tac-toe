# tictactoe.py
# Terminal Tic-Tac-Toe: 2P, Easy CPU, or Unbeatable AI (minimax)

import random

EMPTY = " "
PLAYERS = {"X": "X", "O": "O"}

def new_board():
    return [EMPTY] * 9  # indices 0..8

def print_board(board):
    rows = [board[i:i+3] for i in range(0, 9, 3)]
    print("\n  1 | 2 | 3")
    print(" ---+---+---")
    print("  4 | 5 | 6")
    print(" ---+---+---")
    print("  7 | 8 | 9\n")
    def cell(c): return c if c != EMPTY else "·"
    print(f" {cell(rows[0][0])} | {cell(rows[0][1])} | {cell(rows[0][2])}")
    print("---+---+---")
    print(f" {cell(rows[1][0])} | {cell(rows[1][1])} | {cell(rows[1][2])}")
    print("---+---+---")
    print(f" {cell(rows[2][0])} | {cell(rows[2][1])} | {cell(rows[2][2])}\n")

def available_moves(board):
    return [i for i, v in enumerate(board) if v == EMPTY]

def make_move(board, idx, player):
    if board[idx] == EMPTY:
        board[idx] = player
        return True
    return False

def winner(board):
    lines = [
        (0,1,2), (3,4,5), (6,7,8),      # rows
        (0,3,6), (1,4,7), (2,5,8),      # cols
        (0,4,8), (2,4,6)                # diagonals
    ]
    for a,b,c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def is_draw(board):
    return winner(board) is None and all(v != EMPTY for v in board)

# --------- Easy CPU (random) ----------
def cpu_random(board, cpu_mark):
    return random.choice(available_moves(board))

# --------- Unbeatable CPU (minimax) ----------
def minimax(board, is_maximizing, ai_mark, human_mark):
    w = winner(board)
    if w == ai_mark:
        return 1, None
    if w == human_mark:
        return -1, None
    if is_draw(board):
        return 0, None

    best_move = None
    if is_maximizing:
        best_score = -999
        for move in available_moves(board):
            board[move] = ai_mark
            score, _ = minimax(board, False, ai_mark, human_mark)
            board[move] = EMPTY
            if score > best_score:
                best_score, best_move = score, move
        return best_score, best_move
    else:
        best_score = 999
        for move in available_moves(board):
            board[move] = human_mark
            score, _ = minimax(board, True, ai_mark, human_mark)
            board[move] = EMPTY
            if score < best_score:
                best_score, best_move = score, move
        return best_score, best_move

def cpu_unbeatable(board, cpu_mark):
    human_mark = "O" if cpu_mark == "X" else "X"
    _, move = minimax(board, True, cpu_mark, human_mark)
    return move

# --------- Input helpers ----------
def ask_mode():
    print("Choose mode:")
    print("1) Two players (local)")
    print("2) Vs Computer (easy)")
    print("3) Vs Computer (unbeatable)")
    while True:
        c = input("Enter 1/2/3: ").strip()
        if c in {"1","2","3"}:
            return int(c)
        print("Invalid choice.")

def ask_first_player():
    while True:
        c = input("Who goes first? X or O (default X): ").strip().upper()
        if c in {"X","O"}:
            return c
        if c == "":
            return "X"
        print("Enter X or O.")

def ask_move(board, player):
    while True:
        try:
            pos = int(input(f"{player}'s turn. Choose 1-9: "))
            if pos < 1 or pos > 9:
                print("Pick a number 1-9.")
                continue
            idx = pos - 1
            if board[idx] != EMPTY:
                print("That square is taken. Try again.")
                continue
            return idx
        except ValueError:
            print("Please enter a number.")

def play_game():
    mode = ask_mode()
    first = ask_first_player()
    board = new_board()
    turn = first  # "X" or "O"

    # Assign CPU behavior if needed
    cpu_mark = None
    cpu_fn = None
    if mode == 2:
        cpu_mark = "O" if first == "X" else "X"
        cpu_fn = cpu_random
    elif mode == 3:
        cpu_mark = "O" if first == "X" else "X"
        cpu_fn = cpu_unbeatable

    while True:
        print_board(board)

        # Decide move source: human or cpu
        if cpu_mark is not None and turn == cpu_mark:
            if cpu_fn is cpu_random:
                move = cpu_random(board, cpu_mark)
            else:
                move = cpu_unbeatable(board, cpu_mark)
            print(f"Computer ({turn}) chose {move+1}")
        else:
            move = ask_move(board, turn)

        make_move(board, move, turn)

        w = winner(board)
        if w:
            print_board(board)
            if cpu_mark is not None and w == cpu_mark:
                print(f"Computer ({w}) wins!")
            else:
                print(f"{w} wins!")
            break
        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        # Switch turns
        turn = "O" if turn == "X" else "X"

def main():
    print("=== Tic-Tac-Toe ===")
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
