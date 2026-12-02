board = [" "]*9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def check():
    for a,b,c in wins:
        if board[a]==board[b]==board[c]!=" ":
            return board[a]
    return None

def minimax(player):
    if check()=="O":
        return 1
    if check()=="X":
        return -1
    if " " not in board:
        return 0
    
    scores = [ ]
    for i in range(9):
        if board[i]==" ":
            board[i]=player
            next_player="X" if player=="O" else "O"
            scores.append(minimax(next_player))
            board[i]=" "
    return max(scores) if player=="O" else min(scores)

while True:
    for i in range(0,9,3):
        print(board[i:i+3])
    p=int(input("Enter position(1-9): ")) - 1
    board[p]="X"

    if check()=="X":
        print("You Win")
        break
    if " " not in board:
        print("Draw")
        break

    best = -2
    move = 0

    for i in range(9):
        if board[i]==" ":
            board[i]="O"
            score=minimax("X")
            board[i]=" "

            if score>best:
                best=score
                move=i

    board[move]="O"
    if check()=="O":
        print("Computer Wins")
        break

    if " " not in board:
        print("Draw")
        break
