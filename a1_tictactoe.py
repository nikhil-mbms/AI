NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show(b):
    for r in range(3):
        print(" " + " | ".join(b[3*r:3*r+3]))
        if r < 2:
            print("---+---+---")
    print()

def winner(b):
    for a, c, d in WIN_LINES:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return None

def full(b):
    return " " not in b

def minimax(b, is_max):
    """O (computer) is the maximizer, X (human) is the minimizer."""
    w = winner(b)
    if w == "O":
        return 1
    if w == "X":
        return -1
    if full(b):
        return 0
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_max else "X"
            scores.append(minimax(b, not is_max))
            b[i] = " "
    return max(scores) if is_max else min(scores)

def best_move(b):
    best, move = -2, None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            s = minimax(b, False)
            b[i] = " "
            if s > best:
                best, move = s, i
    return move

# To play interactively, set INTERACTIVE = True
INTERACTIVE = False
scripted_human_moves = [1, 9, 6, 7, 2]      # positions 1-9 chosen by the human (X)

board = [" "] * 9
print("Positions are numbered 1-9 (left to right, top to bottom). Human = X, Computer = O\n")
show(board)
turn = "X"
k = 0
while not winner(board) and not full(board):
    if turn == "X":
        if INTERACTIVE:
            pos = int(input("Enter your move (1-9): ")) - 1
        else:
            while scripted_human_moves[k] - 1 < 0 or board[scripted_human_moves[k] - 1] != " ":
                k += 1
            pos = scripted_human_moves[k] - 1
            k += 1
        board[pos] = "X"
        print(f"Human (X) plays position {pos + 1}")
    else:
        pos = best_move(board)
        board[pos] = "O"
        print(f"Computer (O) plays position {pos + 1}")
    show(board)
    turn = "O" if turn == "X" else "X"

w = winner(board)
print("Result:", f"{w} wins!" if w else "It's a draw!")
