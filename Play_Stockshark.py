from stockfish import Stockfish
from PIL import ImageGrab
from pynput.mouse import Button, Controller
import time
from stockshark import Stockshark

'''#Adjust these numbers as necessary
x1 = 569
y1 = 212
board_len = 1072

#Lichess

x1 = 779
y1 = 212
board_len = 952


x1 = 265
y1 = 212
board_len = 560

x1 = 582
y1 = 204
board_len = 1080

x1 = 277
y1 = 205
board_len = 568

x1 = 615
y1 = 205
board_len = 1016'''

x1 = 264
y1 = 210
board_len = 560

'''x1 = 574
y1 = 212
board_len = 1064'''

x2 = x1 + board_len
y2 = y1 + board_len
width = x2 - x1
height = y2 - y1
square_len = round(width/8)

#Black lowercase, white uppercase
column = ('a','b','c','d','e','f','g','h')

# Provide the path to your Stockfish executable
stockfish = Stockfish("/usr/local/bin/stockfish")
stockshark = Stockshark()

# Set the position using the FEN notation or UCI moves
stockfish.set_fen_position("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")

def getSquare(num):
    return column[num % 8]+str(8 - (num//8))

def makeMove(move):
    try:
        stockfish.make_moves_from_current_position([move])
        stockshark.updateBoard(move)
        #print("move:",move)
        
    except Exception:
        try:
            stockfish.make_moves_from_current_position([move[2:4]+move[:2]])
            stockshark.updateBoard(move[2:4]+move[:2])
            #print("move:",move)
        except Exception:
            if 'h8' in move:
                #print('o-o')
                stockfish.make_moves_from_current_position(['e8g8'])
                stockshark.updateBoard('e8g8')
                stockshark.updateBoard('h8f8')
            elif 'c8' in move:
                #print('o-o-o')
                stockfish.make_moves_from_current_position(['e8c8'])
                stockshark.updateBoard('e8c8')
                stockshark.updateBoard('a8d8')
            elif 'h1' in move:
                #print('O-O')
                stockfish.make_moves_from_current_position(['e1g1'])
                stockshark.updateBoard('e1g1')
                stockshark.updateBoard('h1f1')
            else:
                #print('O-O-O')
                stockfish.make_moves_from_current_position(['e1c1'])
                stockshark.updateBoard('e1c1')
                stockshark.updateBoard('a1d1')

def playMove(move):
    makeMove(move)
    for i in range(2):
        square = move[:2]
        move = move[2:]
        xpos = x1 + square_len//2 + column.index(square[0]) * square_len
        ypos = y1 + square_len//2 + (8 - int(square[-1])) * square_len
        mouse.position = (xpos,ypos)
        time.sleep(0.1)
        mouse.click(Button.left,1)
        time.sleep(0.1)

def stocksharkMove(col,depth):
    best_move = stockshark.iterativeDeepening(stockshark.board,depth,float('-inf'),float('inf'),col)
    print("Eval:",best_move[0])
    playMove(best_move[1])

def opponentMove():
    chart = ImageGrab.grab(bbox = (x1,y1,x2,y2))
    pixels = []
    for y in range(square_len//2,height,square_len):
        for x in range(square_len//2,width,square_len):
            pixels.append(chart.getpixel((x+5,y+5)))

    b = False
    move = ""
    while not b:
        counter = 0
        chart = ImageGrab.grab(bbox = (x1,y1,x2,y2))

        for y in range(square_len//2,height,square_len):
            for x in range(square_len//2,width,square_len):

                if pixels[counter] != chart.getpixel((x+5,y+5)):
                    #print(counter)
                    move += getSquare(counter)
                    b = True
                    
                counter += 1
    try:
        makeMove(move)
    except Exception:
        print(move)
        opponentMove()

white =  input("What color are you playing: ").lower() == 'white'

'''stockshark.board = [
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 8
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 7
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 6
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 5
        ['.', '.', '.', '.', '.', 'k', '.', '.'], # 4
        ['.', '.', '.', '.', '.', '.', 'R', 'K'], # 3
        ['.', '.', '.', '.', '.', '.', '.', 'P'], # 2
        ['.', '.', '.', '.', '.', '.', '.', '.']  # 1
        ]
        # a    b    c    d    e    f    g    h'''

'''stockshark.board = [
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 8
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 7
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 6
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 5
        ['.', '.', '.', '.', '.', 'k', '.', '.'], # 4
        ['.', '.', '.', '.', '.', '.', '.', 'K'], # 3
        ['.', '.', '.', '.', '.', '.', '.', '.'], # 2
        ['.', '.', '.', '.', '.', '.', '.', '.']  # 1
        ]
        # a    b    c    d    e    f    g    h'''

mouse = Controller()
mouse.position = (x1,y1)
mouse.click(Button.left,1)
time.sleep(1)

stockshark.displayBoard()
if white:
    while True:
        stocksharkMove(True,3)
        stockshark.displayBoard()
        opponentMove()
        stockshark.displayBoard()
else:
    while True:
        opponentMove()
        stockshark.displayBoard()
        stocksharkMove(False,3)
        stockshark.displayBoard()

        


        



