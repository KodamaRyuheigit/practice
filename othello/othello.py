class Board:
    def create_board(self):
        board = [["   " for i in range(8)] for i in range(8)]
        board[3][3]=" o "
        board[4][4]=" o "
        board[3][4]= " x "
        board[4][3]= " x "
        return board
    
    def display_board(self,board):
        for i in range(8):
            print('|'.join(board[i]))
            print("-------------------------------")


class Player:
    def player_input(self,game,board,symbol): 
        while True:
            while True:
                try:
                    A, B = map(int, input().split())
                    break
                except ValueError:
                    print("入力方法が間違っています。例:3 6")
            if 0<= A <=7 and 0<= B <=7:
                if board[A][B]=="   ":
                    if (A,B) in game.can_place(board,symbol):
                        print("置けました")
                        return A,B,symbol
                    else:
                        print("ここには置けません")
                else:
                    print("ここには置けません")
            else:
                print("範囲外です")


class Game:
    def __init__(self):
        self.places = {}

    def can_place(self,board,symbol):
        self.places.clear()
        if symbol == " o ":
            enemy = " x "
        else:
            enemy = " o "
        for i in range(8):
            for j in range(8):
                if board[i][j] ==symbol:
                    #左方向
                    if j-1 >=0 and board[i][j-1]==enemy:
                        for k in range(2,8):
                            if j-k <0:
                                break
                            if board[i][j-k] == enemy:
                                continue
                            elif board[i][j-k] == "   ":
                                if (i,j-k) not in self.places:
                                    self.places[(i,j-k)]=[]
                                for l in range(1,k):
                                    self.places[(i, j-k)].append((i,j-k+l))
                                break
                            else:
                                break
                    #右方向
                    if j+1 < 8 and board[i][j+1] == enemy:
                        for k in range(2, 8):
                            if j+k >= 8:
                                break
                            if board[i][j+k] == enemy:
                                continue
                            elif board[i][j+k] == "   ":
                                if (i,j+k) not in self.places:
                                    self.places[(i,j+k)]=[]
                                for l in range(1,k):
                                    self.places[(i,j+k)].append((i, j+k-l))
                                break
                            else:
                                break
                    #上方向
                    if i-1 >= 0 and board[i-1][j] == enemy:
                        for k in range(2, 8):
                            if i-k < 0:
                                break
                            if board[i-k][j] == enemy:
                                continue
                            elif board[i-k][j] == "   ":
                                if (i-k,j) not in self.places:
                                    self.places[(i-k,j)]=[]
                                for l in range(1,k):
                                    self.places[(i-k,j)].append((i-k+l, j))
                                break
                            else:
                                break
                    #下方向
                    if i+1 < 8 and board[i+1][j] == enemy:
                        for k in range(2, 8):
                            if i+k >= 8:
                                break
                            if board[i+k][j] == enemy:
                                continue
                            elif board[i+k][j] == "   ":
                                if (i+k,j) not in self.places:
                                    self.places[(i+k,j)]=[]
                                for l in range(1,k):
                                    self.places[(i+k,j)].append((i+k-l, j))
                                break
                            else:
                                break
                    #左上方向
                    if i-1 >= 0 and j-1 >= 0 and board[i-1][j-1] == enemy:
                        for k in range(2, 8):
                            if i-k < 0 or j-k < 0:
                                break
                            if board[i-k][j-k] == enemy:
                                continue
                            elif board[i-k][j-k] == "   ":
                                if (i-k,j-k) not in self.places:
                                    self.places[(i-k,j-k)]=[]
                                for l in range(1,k):
                                    self.places[(i-k,j-k)].append((i-k+l, j-k+l))
                                break
                            else:
                                break
                    #右上方向
                    if i-1 >= 0 and j+1 < 8 and board[i-1][j+1] == enemy:
                        for k in range(2, 8):
                            if i-k < 0 or j+k >= 8:
                                break
                            if board[i-k][j+k] == enemy:
                                continue
                            elif board[i-k][j+k] == "   ":
                                if (i-k,j+k) not in self.places:
                                    self.places[(i-k,j+k)]=[]
                                for l in range(1,k):
                                    self.places[(i-k,j+k)].append((i-k+l, j+k-l))
                                break
                            else:
                                break
                    #左下方向
                    if i+1 < 8 and j-1 >= 0 and board[i+1][j-1] == enemy:
                        for k in range(2, 8):
                            if i+k >= 8 or j-k < 0:
                                break
                            if board[i+k][j-k] == enemy:
                                continue
                            elif board[i+k][j-k] == "   ":
                                if (i+k,j-k) not in self.places:
                                    self.places[(i+k,j-k)]=[]
                                for l in range(1,k):
                                    self.places[(i+k,j-k)].append((i+k-l, j-k+l))
                                break
                            else:
                                break
                    #右下方向
                    if i+1 < 8 and j+1 < 8 and board[i+1][j+1] == enemy:
                        for k in range(2, 8):
                            if i+k >= 8 or j+k >= 8:
                                break
                            if board[i+k][j+k] == enemy:
                                continue
                            elif board[i+k][j+k] == "   ":
                                if (i+k,j+k) not in self.places:
                                    self.places[(i+k,j+k)]=[]
                                for l in range(1,k):
                                    self.places[(i+k,j+k)].append((i+k-l, j+k-l))
                                break
                            else:
                                break
        return self.places

    def update_board(self,board,A,B,symbol):
        if symbol == " o ":
            enemy = " x "
        else:
            enemy = " o "
        if (A,B) in self.places:
            board[A][B] = symbol
            for i,j in self.places[(A,B)]:
                board[i][j]=symbol

class Judge:             
    def count_symbol(self,board):
        count_player1 =0
        count_player2 =0
        for i in range(8):
            for j in range(8):
                if board[i][j]==" o ":
                    count_player1 += 1
                elif board[i][j]==" x ":
                    count_player2 += 1
                else:
                    pass
        return count_player1,count_player2
    
    def judge_win(self,board):
        count_player1,count_player2 = self.count_symbol(board)
        if count_player1 > count_player2:
            print("Player1 WIN")
        elif count_player2>count_player1:
            print("Player2 WIN")
        else:
            print("DRAW")


def main():
    board_instance=Board()
    game_instance=Game()
    player_instance=Player()
    judge_instance=Judge()
    board=board_instance.create_board()
    board_instance.display_board(board)
    while True:
        if game_instance.can_place(board," o "):
            print("Player1 置く場所を入力してください")
            A,B,symbol=player_instance.player_input(game_instance,board," o ")
            game_instance.update_board(board,A,B,symbol)
            board_instance.display_board(board)
        else:
            print("Player1:置ける場所がありません")
            if game_instance.can_place(board," x ")=={}:
                judge_instance.judge_win(board)
                break
        if game_instance.can_place(board," x "):
            print("Player2:置く場所を入力してください")
            A,B,symbol=player_instance.player_input(game_instance,board," x ")
            game_instance.update_board(board,A,B,symbol)
            board_instance.display_board(board)
        else:
            print("Player2:置ける場所がありません")
            if game_instance.can_place(board," o ")=={}:
                judge_instance.judge_win(board)
                break
if __name__ == "__main__":
    main()