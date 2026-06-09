import random
board = [" " for _ in range(9)]
def display_board():
    print()
    print(f" {board[0]} |{board[1]} |{board[2]} ")
    print("---|---|---|")
    print(f" {board[3]} |{board[4]} |{board[5]} ")
    print("---|---|---|")
    print(f" {board[6] }|{board[7] }|{board[8]} ")
    print("---|---|---|")
    print()
def winner(player):
    positions = [
        [0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for p in positions:
        if(board[p[0]] == player and board[p[1]] == player and board[p[2]] == player ):
            return True
    return False
def board_full():
    return " " not in board
def humanmove ():
    while True :
        try:
            move=int(input("Enter the position:"))-1
            if 0<= move <=8 and board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Try")
        except ValueError:
            print("Please enter the valid number between 1 and 9.")
def aimove():
    print("AI turn")
    emptypositions = []
    for i in range(9):
        if board[i] == " ":
            emptypositions.append(i)
    print(emptypositions)        
    move=random.choice(emptypositions)
    board[move]= "O"
    print(f" AI selected position {move + 1}")
while True:
        display_board()
        
        humanmove()
        if winner("X"):
          display_board()
          print("YOU WIN!!!!")
          break
        if board_full():
             display_board()
             print("DRAW")
             break
        aimove()
        if winner("O"):
            display_board()
            print("AI WIN!!!!")
            break
        if board_full():
             display_board()
             print("DRAW")
                     









                
