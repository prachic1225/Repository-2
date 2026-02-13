board = [" "]*9

def show():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])

def win(player):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),
            (1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(all(board[i] == player for i in w) for w in wins)

player = "X"
for _ in range(9):
    show()
    move = int(input(f"Player {player} (1-9): ")) - 1
    if board[move] == " ":
        board[move] = player
        if win(player):
            show()
            print("🎉 Player", player, "wins!")
            break
        player = "O" if player == "X" else "X"
else:
    print("It's a draw!")
