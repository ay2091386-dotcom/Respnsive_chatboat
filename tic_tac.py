import math

# Initialize board
board = [" " for _ in range(9)]  # 3x3 grid flattened

def print_board():
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")

def is_winner(brd, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    return any(all(brd[i] == player for i in cond) for cond in win_conditions)

def is_draw(brd):
    return " " not in brd

def minimax(brd, depth, is_maximizing, alpha, beta):
    if is_winner(brd, "O"):  # AI wins
        return 1
    elif is_winner(brd, "X"):  # Human wins
        return -1
    elif is_draw(brd):
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for i in range(9):
            if brd[i] == " ":
                brd[i] = "O"
                eval = minimax(brd, depth + 1, False, alpha, beta)
                brd[i] = " "
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if brd[i] == " ":
                brd[i] = "X"
                eval = minimax(brd, depth + 1, True, alpha, beta)
                brd[i] = " "
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
        return min_eval

def ai_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False, -math.inf, math.inf)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

def player_move():
    while True:
        move = input("Enter your move (1-9): ")
        if move.isdigit() and 1 <= int(move) <= 9:
            move = int(move) - 1
            if board[move] == " ":
                board[move] = "X"
                break
        print("Invalid move. Try again.")

def main():
    print("Welcome to Tic-Tac-Toe! You are X, AI is O.")
    print_board()

    while True:
        player_move()
        print_board()
        if is_winner(board, "X"):
            print("You win! 🎉")
            break
        if is_draw(board):
            print("It's a draw!")
            break

        ai_move()
        print("\nAI's Move:")
        print_board()
        if is_winner(board, "O"):
            print("AI wins! 😈")
            break
        if is_draw(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()

