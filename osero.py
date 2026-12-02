def creat_boad():
    boad = [["   " for i in range(8)] for i in range(8)]
    boad[3][3]=" o "
    boad[4][4]=" o "
    boad[3][4]= " x "
    boad[4][3]= " x "
    return boad
def display_boad(boad):
    for i in range(8):
        print('|'.join(boad[i]))
        print("-------------------------------")

def player1_input(game,boad): 
    while True:
        A, B = map(int, input("Player1:").split())
        if 0<= A <=7 and 0<= B <=7:
            if boad[A][B]=="   ":
                if (A,B) in game.can_place(boad," o "):
                    print("置けました")
                    return A,B," o "
                else:
                    print("ここには置けません")
            else:
                print("ここには置けません")
        else:
            print("範囲外です")

def player2_input(game,boad):
    while True:
        A, B = map(int, input("Player2:").split())
        if 0<= A <=7 and 0<= B <=7:
            if boad[A][B]=="   ":
               if (A,B) in game.can_place(boad," x "):
                    print("置けました")
                    return A,B," x "
               else: 
                   print("ここには置けません")
            else:
                print("ここには置けません")
        else:
            print("範囲外です")
class Game:
    def __init__(self):
        self.places = {}
    def can_place(self,boad,symbol):
        if symbol == " o ":
            enemy = " x "
        else:
            enemy = " o "
        for i in range(8):
            for j in range(8):
                if boad[i][j] ==symbol:
                    #左方向
                    if j-1 >=0 and boad[i][j-1]==enemy:
                        for k in range(2,8):
                            if j-k <0:
                                break
                            if boad[i][j-k] == enemy:
                                continue
                            elif boad[i][j-k] == "   ":
                                self.places[(i,j-k)]=[]
                                for l in range(1,k):
                                    self.places[(i, j-k)].append((i,j-k+l))
                                break
                            else:
                                break
                    #右方向
                    if j+1 < 8 and boad[i][j+1] == enemy:
                        for k in range(2, 8):
                            if j+k >= 8:
                                break
                            if boad[i][j+k] == enemy:
                                continue
                            elif boad[i][j+k] == "   ":
                                self.places[(i,j+k)]=[]
                                for l in range(1,k):
                                    self.places[(i,j+k)].append((i, j+k-l))
                                break
                            else:
                                break
                    #上方向
                    if i-1 >= 0 and boad[i-1][j] == enemy:
                        for k in range(2, 8):
                            if i-k < 0:
                                break
                            if boad[i-k][j] == enemy:
                                continue
                            elif boad[i-k][j] == "   ":
                                self.places[(i-k,j)]=[]
                                for l in range(1,k):
                                    self.places[(i-k,j)].append((i-k+l, j))
                                break
                            else:
                                break
                    #下方向
                    if i+1 < 8 and boad[i+1][j] == enemy:
                        for k in range(2, 8):
                            if i+k >= 8:
                                break
                            if boad[i+k][j] == enemy:
                                continue
                            elif boad[i+k][j] == "   ":
                                self.places[(i+k,j)]=[]
                                for l in range(1,k):
                                    self.places[(i+k,j)].append((i+k-l, j))
                                break
                            else:
                                break
                    #左上方向
                    if i-1 >= 0 and j-1 >= 0 and boad[i-1][j-1] == enemy:
                        for k in range(2, 8):
                            if i-k < 0 or j-k < 0:
                                break
                            if boad[i-k][j-k] == enemy:
                                continue
                            elif boad[i-k][j-k] == "   ":
                                self.places[(i-k,j-k)]=[]
                                for l in range(1,k):
                                    self.places[(i-k,j-k)].append((i-k+l, j-k+l))
                                break
                            else:
                                break
                    #右上方向
                    if i-1 >= 0 and j+1 < 8 and boad[i-1][j+1] == enemy:
                        for k in range(2, 8):
                            if i-k < 0 or j+k >= 8:
                                break
                            if boad[i-k][j+k] == enemy:
                                continue
                            elif boad[i-k][j+k] == "   ":
                                self.places[(i-k,j+k)]=[]
                                for l in range(1,k):
                                    self.places[(i-k,j+k)].append((i-k+l, j+k-l))
                                break
                            else:
                                break
                    #左下方向
                    if i+1 < 8 and j-1 >= 0 and boad[i+1][j-1] == enemy:
                        for k in range(2, 8):
                            if i+k >= 8 or j-k < 0:
                                break
                            if boad[i+k][j-k] == enemy:
                                continue
                            elif boad[i+k][j-k] == "   ":
                                self.places[(i+k,j-k)]=[]
                                for l in range(1,k):
                                    self.places[(i+k,j-k)].append((i+k-l, j-k+l))
                                break
                            else:
                                break
                    #右下方向
                    if i+1 < 8 and j+1 < 8 and boad[i+1][j+1] == enemy:
                        for k in range(2, 8):
                            if i+k >= 8 or j+k >= 8:
                                break
                            if boad[i+k][j+k] == enemy:
                                continue
                            elif boad[i+k][j+k] == "   ":
                                self.places[(i+k,j+k)]=[]
                                for l in range(1,k):
                                    self.places[(i+k,j+k)].append((i+k-l, j+k-l))
                                break
                            else:
                                break
        return self.places

    def update_boad(self,boad,A,B,symbol):
        if symbol == " o ":
            enemy = " x "
        else:
            enemy = " o "
        boad[A][B] = symbol
        if (A,B) in self.places:
            for i,j in self.places[(A,B)]:
                boad[i][j]=symbol

def main():
    boad = creat_boad()
    display_boad(boad)
    game=Game()
    while True:
        A,B,symbol=player1_input(game,boad)
        game.update_boad(boad,A,B,symbol)
        display_boad(boad)
        A,B,symbol=player2_input(game,boad)
        game.update_boad(boad,A,B,symbol)
        display_boad(boad)
if __name__ == "__main__":
    main()