board = [' ' for _ in range(9)]


def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(player):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_draw():
    return ' ' not in board


def minimax(is_maximizing):
    # AI wins
    if check_winner('O'):
        return 10
    # Human wins
    if check_winner('X'):
        return -10
    # Draw
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(False)
                board[i] = ' '
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(True)
                board[i] = ' '
                best_score = min(best_score, score)
        return best_score


def best_move():
    best_score = -float('inf')
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move


# Main Game
print("Tic-Tac-Toe")
print("You are X, Computer is O")

while True:
    print_board()
    # Human move
    try:
        player_move = int(input("Enter your move (1-9): ")) - 1
    except ValueError:
        print("Please enter a number from 1 to 9.")
        continue

    if player_move < 0 or player_move > 8 or board[player_move] != ' ':
        print("Invalid move. Try again.")
        continue

    board[player_move] = 'X'

    if check_winner('X'):
        print_board()
        print("You win!")
        break

    if is_draw():
        print_board()
        print("It's a draw!")
        break

    # Computer move
    computer_move = best_move()
    board[computer_move] = 'O'
    print("Computer chose position:", computer_move + 1)

    if check_winner('O'):
        print_board()
        print("Computer wins!")
        break

    if is_draw():
        print_board()
        print("It's a draw!")
        break
