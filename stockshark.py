import copy
import random
class Stockshark:
    def __init__(self):
        self.column = ('a','b','c','d','e','f','g','h')
        #x - number
        #y - file
        self.board = [
        ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'], # 8
        ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'], # 7
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 6
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 5
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 4
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 3
        ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'], # 2
        ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']  # 1
        ]
        # a    b    c    d    e    f    g    h

        self.white_king = (7,4)
        self.black_king = (0,4)
        self.positions = []

        self.pawn_opening_middlegame = [
            [0,   0,   0,   0,   0,   0,  0,   0],
            [-35, -1, -20, -23, -15,  24, 38, -22],
            [-26, -4,  -4, -10,   3,   3, 33, -12],
            [-27, -2,  -5,  68,  68,   6, 10, -25],
            [-14, 13,   6,  68,  68,  12, 17, -23],
            [-6,   7,  42,  58,  65,  56, 25, -20],
            [98, 134,  42,  48,  48, 126, 34, -11],
            [ 0,  0,   0,   0,   0,   0, 0,   0]
        ]

        self.pawn_endgame = [
            [100, 100, 100, 100, 100, 100, 100, 100],
            [90, 90, 90, 90, 90, 90, 90, 90],
            [80, 80, 80, 80, 80, 80, 80, 80],
            [60, 60, 60, 60, 60, 60, 60, 60],
            [50, 50, 50, 50, 50, 50, 50, 50],
            [40, 40, 40, 40, 40, 40, 40, 40],
            [20, 20, 20, 20, 20, 20, 20, 20],
            [0, 0, 0, 0, 0, 0, 0, 0]
        ]
        self.knight = [
            [-105, -21, -58, -33, -17, -28, -19, -23],
            [-29, -53, -12, -3, -1, 18, -14, -19],
            [-23, -9, 12, 10, 19, 17, 25, -16],
            [-13, 4, 16, 13, 28, 19, 21, -8],
            [-9, 17, 19, 53, 37, 69, 18, 22],
            [-47, 60, 37, 65, 84, 129, 73, 44],
            [-73, -41, 72, 36, 23, 62, 7, -17],
            [-167, -89, -34, -49, 61, -97, -15, -107]
        ]

        self.bishop = [
            [-33,  -3, -14, -21, -13, -12, -39, -21],
            [  4,  15,  16,   0,   7,  21,  33,   1],
            [  0,  15,  15,  15,  14,  27,  18,  10],
            [ -6,  13,  13,  26,  34,  12,  10,   4],
            [ -4,   5,  19,  50,  37,  37,   7,  -2],
            [-16,  37,  43,  40,  35,  50,  37,  -2],
            [-26,  16, -18, -13,  30,  59,  18, -47],
            [-29,   4, -82, -37, -25, -42,   7,  -8]
        ]

        self.rook = [
            [-8, -18,   1,  17,  16,  7, -26, -16],
            [-44, -16, -20,  -9, -1, 11,  -6, -71],
            [-45, -25, -16, -17,  3,  0,  -5, -33],
            [-36, -26, -12,  -1,  9, -7,   6, -23],
            [-24, -11,   7,  26, 24, 35,  -8, -20],
            [-5,  19,  26,  36, 17, 45,  61,  16],
            [ 27,  32,  58,  62, 80, 67,  26,  44],
            [ 0,  -10,  32,  51, 63,   9,-10,  0]
        ]


        self.queen = [
            [-1, -18,  -9,  10, -15, -25, -31, -50],
            [-35,  -8,  11,   2,   8,  15,  -3,   1],
            [-14,   2, -11,  -2,  -5,   2,  14,   5],
            [ -9, -26,  -9, -10,  -2,  -4,   3,  -3],
            [-27, -27, -16, -16,  -1,  17,  -2,   1],
            [-13, -17,   7,   8,  29,  56,  47,  57],
            [-24, -39,  -5,   1, -16,  57,  28,  54],
            [-28,   0,  19,  12,  12,  15,  18,  19]
        ]

        self.king_middlegame = [
            [-15,  36,  12, -54,   8, -28,  24,  14],
            [  1,   7,  -8, -64, -43, -16,   9,   8],
            [-14, -14, -22, -46, -44, -30, -15, -27],
            [-49,  -1, -27, -39, -46, -44, -33, -51],
            [-17, -20, -12, -27, -30, -25, -14, -36],
            [ -9,  24,   2, -16, -20,   6,  22, -22],
            [ 29,  -1, -20,  -38,  -35,  -4, 9, -8],
            [-65,  23,  16, -15, -20, -4,   2,  13]
        ]

        self.king_endgame = [
            [-53, -34, -21, -11, -28, -14, -24, -43],
            [-27, -11,   4,  13,  14,   4,  -5, -17],
            [-19,  -3,  11,  21,  23,  16,   7,  -9],
            [-18,  -4,  21,  24,  27,  23,   9, -11],
            [ -8,  22,  24,  27,  26,  33,  26,   3],
            [ 10,  17,  23,  15,  20,  45,  44,  13],
            [-12,  17,  14,  17,  17,  38,  23,  11],
            [-74, -35, -18, -18, -11,  15,   4, -17]
        ]

        self.current_eval = self.eval(self.board)
        
    def getKnightMoves(self,board,coords):
        #(0,1)
        k_moves = []
        square = self.coordsToSquare(coords)
        for j in range(-2,3,4):
            for i in range(-1,2,2):
                #print(i,j)
                if self.isAvailable(board,coords,(coords[0] + j,coords[1] + i)) != False:
                    k_moves.append(square+self.coordsToSquare((coords[0] + j,coords[1] + i)))
                if self.isAvailable(board,coords,(coords[0] + i,coords[1] + j)) != False:
                    k_moves.append(square+self.coordsToSquare((coords[0] + i,coords[1] + j)))
        return k_moves

    def getRookMoves(self,board,coords):
        #right
        r_moves = []
        square = self.coordsToSquare(coords)
        for i in range(1,8-coords[1]):
            val = self.isAvailable(board,coords,(coords[0],coords[1]+i))
            if val != False:
                r_moves.append(square+self.coordsToSquare((coords[0],coords[1]+i)))
            if val != True:
                break

        #left
        for i in reversed(range(-coords[1],0,1)):
            val = self.isAvailable(board,coords,(coords[0],coords[1]+i))
            if val != False:
                r_moves.append(square+self.coordsToSquare((coords[0],coords[1]+i)))
            if val != True:
                break

        #up
        for i in reversed(range(-coords[0],0,1)):
            val = self.isAvailable(board,coords,(coords[0]+i,coords[1]))
            if val != False:
                r_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1])))
            if val != True:
                break

        #down
        for i in range(1,8-coords[0]):
            val = self.isAvailable(board,coords,(coords[0]+i,coords[1]))
            if val != False:
                r_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1])))
            if val != True:
                break

        return r_moves

    def getBishopPath(self,board,square,coords,d):
        m = []
        new_coords = list(coords)
        while True:
            new_coords[0] += d[0]
            new_coords[1] += d[1]
            val = self.isAvailable(board,coords,new_coords)
            if val != False:
                m.append(square+self.coordsToSquare(new_coords))
            if val != True:
                return m
        
    def getBishopMoves(self,board,coords):
        square = self.coordsToSquare(coords)
        return self.getBishopPath(board,square,coords,(-1,-1)) + self.getBishopPath(board,square,coords,(1,-1)) + self.getBishopPath(board,square,coords,(-1,1)) + self.getBishopPath(board,square,coords,(1,1))

    def getQueenMoves(self,board,coords):
        return self.getRookMoves(board,coords) + self.getBishopMoves(board,coords)
        
    def coordsToSquare(self,coords):
        return self.column[coords[1]]+str(8 - coords[0])

    def squareToCoords(self,square):
        return (8-int(square[1]),self.column.index(square[0]))

    def getPawnMoves(self,board,coords):
        p_moves = []
        square = self.coordsToSquare(coords)
        if board[coords[0]][coords[1]].islower():
            i = 1
        else:
            i = -1
            
        if 0 <= coords[0] + i <= 7 and board[coords[0]+i][coords[1]] == '.':
            if coords[0]+i == 7 or coords[0]+i == 0:
                p_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1]))+'q')
                p_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1]))+'n')
                p_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1]))+'b')
                p_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1]))+'r')
                
            else:
                p_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1])))

        if i == 1 and coords[0] == 1 and board[coords[0]+2][coords[1]] == '.' and board[coords[0]+1][coords[1]] == '.':
            p_moves.append(square+self.coordsToSquare((coords[0]+2,coords[1])))
        elif i == -1 and coords[0] == 6 and board[coords[0]-2][coords[1]] == '.' and board[coords[0]-1][coords[1]] == '.':
            p_moves.append(square+self.coordsToSquare((coords[0]-2,coords[1])))

        for j in range(-1,2,2):
            if self.isAvailable(board,coords,(coords[0]+i,coords[1]+j)) == None:
                 p_moves.append(square+self.coordsToSquare((coords[0]+i,coords[1]+j)))
        return p_moves

    #should take in board as param
    def check(self,board,coords,col):
        if col:
            pieces = ('n','q','b','r','p',-1)
        else:
            pieces = ('N','Q','B','R','P',1)
        knight = self.getKnightMoves(board,coords)
        for moves in knight:
            c = self.squareToCoords(moves[2:])
            if board[c[0]][c[1]] == pieces[0]:
                return True

        rook = self.getRookMoves(board,coords)
        for moves in rook:
            c = self.squareToCoords(moves[2:])
            if board[c[0]][c[1]] == pieces[1] or board[c[0]][c[1]] == pieces[3]:
                return True

        bishop = self.getBishopMoves(board,coords)
        for moves in bishop:
            c = self.squareToCoords(moves[2:])
            if board[c[0]][c[1]] == pieces[1] or board[c[0]][c[1]] == pieces[2]:
                return True

        for i in range(-1,2,2):
            try:
                if board[coords[0]+pieces[5]][coords[1]+i] == pieces[4]:
                    return True
            except Exception:
                continue
        return False

    def getKingMoves(self,board,coords):
        square = self.coordsToSquare(coords)
        k_moves = []
        for j in range(-1,2,1):
            for i in range(-1,2,1):
                if j != 0 or i != 0:
                    b = False
                    new_coords = (coords[0]+i,coords[1]+j)
                    if self.isAvailable(board,coords,new_coords) != False and not self.check(board,new_coords,board[coords[0]][coords[1]].isupper()) and not self.kingsTouching(self.push(board,self.coordsToSquare(coords)+self.coordsToSquare(new_coords)),board[coords[0]][coords[1]].isupper()):
                         k_moves.append(square+self.coordsToSquare(new_coords))
        return k_moves

    def kingsTouching(self,board,col):
        king_pos = self.getKingPos(board,col)
        other_king_pos = self.getKingPos(board,not col)
        x1,y1 = king_pos
        x2,y2 = other_king_pos
        return abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1
   
    def moveResultsInCheck(self,board,move,col):
        board = self.push(board,move)
        king_pos = self.getKingPos(board,col)
        #other_king_pos = self.getKingPos(board,not col)
        incheck = self.check(board,king_pos,col)
        return incheck
                                
    def isAvailable(self,board,start,end):
        try:
            if not (0 <= end[0] < 8 and 0 <= end[1] < 8):
                return False
            elif board[end[0]][end[1]] == '.':
                return True
            elif (board[start[0]][start[1]].islower() != board[end[0]][end[1]].islower()):
                return None
            return False
        except Exception:
            return False

    def updateBoard(self,move):
        start = self.squareToCoords(move[:2])
        end = self.squareToCoords(move[2:4])
        if move[-1].isalpha():
            if end[0] == 0:
                self.board[start[0]][start[1]], self.board[end[0]][end[1]] = '.', move[-1].upper()
            else:
                self.board[start[0]][start[1]], self.board[end[0]][end[1]] = '.', move[-1].lower()
        else:
            self.board[start[0]][start[1]], self.board[end[0]][end[1]] = '.', self.board[start[0]][start[1]]
            if self.board[start[0]][start[1]] == 'K':
                self.white_king = end
            elif self.board[start[0]][start[1]] == 'k':
                self.black_king = end
        self.positions.append(self.boardToString(self.board))
        self.current_eval = self.eval(self.board)

    def push(self,board,move):
        start = self.squareToCoords(move[:2])
        end = self.squareToCoords(move[2:4])
        b = copy.deepcopy(board)
        if move[-1].isalpha():
            if end[0] == 0:
                b[start[0]][start[1]], b[end[0]][end[1]] = '.', move[-1].upper()
            else:
                b[start[0]][start[1]], b[end[0]][end[1]] = '.', move[-1].lower()
        else:
            b[start[0]][start[1]], b[end[0]][end[1]] = '.', b[start[0]][start[1]]
        return b

    def displayBoard(self):
        for i in range(8):
            for j in range(8):
                print(self.board[i][j],end = ' ')
            print('  ',8-i,end = ' ')
            print()
        print('\na b c d e f g h')

    def applyPieceTable(self,table,coords,col,neg):
        if not col:
            x = 7 - coords[0]
        else:
            x = coords[0]
        #print(table[x][coords[1]], end = " ")
        return table[x][coords[1]]/100*neg
        

    def eval(self,board):#,num_of_legal_moves):
        e = 0
        piece_counter = 0
        pawns = []
        kings = []
        
        for x in range(8):
            for y in range(8):
                piece = board[x][y]
                if piece == '.':
                    continue
                elif piece.islower():
                    neg = -1
                else:
                    neg = 1
                if piece.lower() == 'p':
                    e += 1*neg
                    pawns.append(((x,y),neg == 1,neg))
                elif piece.lower() == 'n':
                    e += 3*neg + self.applyPieceTable(self.knight,(x,y),neg == 1,neg)
                    piece_counter += 1
                elif piece.lower() == 'b':
                    e += 3.2*neg + self.applyPieceTable(self.bishop,(x,y),neg == 1,neg)
                    piece_counter += 1
                elif piece.lower() == 'r':
                    e += 5*neg + self.applyPieceTable(self.rook,(x,y),neg == 1,neg)
                    piece_counter += 1
                elif piece.lower() == 'q':
                    e += 9*neg + self.applyPieceTable(self.queen,(x,y),neg == 1,neg)
                    piece_counter += 1
                else:
                    kings.append(((x,y),neg == 1,neg))
                    
        if piece_counter <= 4:
            for pawn in pawns:
                e += self.applyPieceTable(self.pawn_endgame,pawn[0],pawn[1],pawn[2])
            for king in kings:
                e += self.applyPieceTable(self.king_endgame,king[0],king[1],king[2])
        else:
            for pawn in pawns:
                e += self.applyPieceTable(self.pawn_opening_middlegame,pawn[0],pawn[1],pawn[2])
            for king in kings:
                e += self.applyPieceTable(self.king_middlegame,king[0],king[1],king[2])

        return round(e,4) + random.randint(-50,50)/1000

    def gameOver(self,board,col,legalMoves):
        for x in range(8):
            for y in range(8):
                if col and board[x][y] == 'K':
                    king_pos = (x,y)
                    if len(legalMoves) == 0:
                        if self.check(board,king_pos,col):
                            return [True,float('-inf')]
                        else: return [True,0]
                    else: return [False]
                elif not col and board[x][y] == 'k':
                    king_pos = (x,y)
                    if len(legalMoves) == 0:
                        if self.check(board,king_pos,col):
                            return [True,float('inf')]
                        else: return [True,0]
                    else: return [False]
        return [False]

    def miniMax(self, board, depth, alpha, beta, col):
        moves = self.getLegalMoves(board, col)
        captures = self.getCaptures(board, moves)
        moves = captures + [move for move in moves if move not in captures]

        best_move = None
        
        if self.gameOver(board, col, moves)[0]:
            return self.gameOver(board, col, moves)[1], None
        elif depth == 0:
            '''moves = self.getCaptures(board,moves)
            if len(moves) > 0:
                depth = 1
            else:'''
            return self.eval(board), None  
        
        if col:
            maxEval = float('-inf')
            for move in moves:
                eval, _ = self.miniMax(self.push(board, move), depth - 1, alpha, beta, False)
                if eval > maxEval:
                    maxEval = eval
                    best_move = move
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
                elif self.positions.count(self.boardToString(board)) >= 2:
                    return 0,best_move

            return maxEval, best_move
        else:
            minEval = float('inf')
            for move in moves:
                eval, _ = self.miniMax(self.push(board, move), depth - 1, alpha, beta, True)
                if eval < minEval:
                    minEval = eval
                    best_move = move
                beta = min(beta, eval)
                if beta <= alpha:
                    break
                elif self.positions.count(self.boardToString(board)) >= 2:
                    return 0,best_move
            return minEval, best_move

    def getCheckMoves(self,board,moves,col):
        checks = []
        for move in moves:
            if self.moveResultsInCheck(board,move,not col):
                checks.append(move)
        return checks
                
    def iterativeDeepening(self,board, depth, alpha, beta, col):
        evaluation = self.miniMax(board, depth, alpha, beta, col)
        if (evaluation[0] == float('inf') and col) or (evaluation[0] == float('-inf') and not col):
            for i in range(2,depth):
                eval = self.miniMax(board, i, alpha, beta, col)
                if eval[0] == float('inf') and col:
                    return eval
                elif eval[0] == float('-inf') and not col:
                    return eval
        return evaluation
            
    def getLegalMoves(self,board,col):
        moves = []
        if col:
            pieces = ('N','R','B','Q','P','K')
        else:
            pieces = ('n','r','b','q','p','k')
        for y in range(8):
            for x in range(8):
                if board[x][y] == pieces[0]:
                    moves += self.getKnightMoves(board,(x,y))
                elif board[x][y] == pieces[1]:
                    moves += self.getRookMoves(board,(x,y))
                elif board[x][y] == pieces[2]:
                    moves += self.getBishopMoves(board,(x,y))
                elif board[x][y] == pieces[3]:
                    moves += self.getQueenMoves(board,(x,y))
                elif board[x][y] == pieces[4]:
                    moves += self.getPawnMoves(board,(x,y))
                elif board[x][y] == pieces[5]:
                    moves += self.getKingMoves(board,(x,y))
        i = 0
        while i < len(moves):
            if self.moveResultsInCheck(board,moves[i],col):
                moves.pop(i)
            else:
                i += 1
        return moves

    def boardToString(self,board):
        s = ''
        for x in range(8):
            for y in range(8):
                s += board[x][y]
        return s

    def getKingPos(self, board, col):
        king_char = 'K' if col else 'k'
        for x in range(8):
            for y in range(8):
                if board[x][y] == king_char:
                    return (x, y)
        return None
        
    def getCaptures(self,board,legalMoves):
        captures = []
        for move in legalMoves:
            coords = self.squareToCoords(move[2:])
            if board[coords[0]][coords[1]] != '.':
                captures.append(move)
        return captures           
