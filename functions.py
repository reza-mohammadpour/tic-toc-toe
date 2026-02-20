from random import randint

board_list = [ '_', '_', '_', '_', '_', '_', '_', '_', '_']
turn = 'x'
winner = 'drow'

def print_game(board_list):
    print(f" {board_list[0]} {board_list[1]} {board_list[2]}")
    print(f" {board_list[3]} {board_list[4]} {board_list[5]}")
    print(f" {board_list[6]} {board_list[7]} {board_list[8]}")

def move_to_list(board_list, player_symbol, move=randint(0 , 8)):
    board_list[move] = player_symbol

def is_legal(board_list, move):
    if (board_list[move]=='_'):
        return True
    else:
        return False
    
def get_move(board_list, turn):
    legal = False
    while (not legal):
        move = int(input(f"chose a move for {turn} 0 ... 8 :"))
        legal= is_legal(board_list, move)
    return move

def say_turn(turn):
    if turn=='x':
        return 'o'
    if turn=='o':
        return 'x'

def dooz(board_list):
    if(board_list[0]==board_list[1]==board_list[2]!='_'):
        return True
    if(board_list[3]==board_list[4]==board_list[5]!='_'):
        return True
    if(board_list[6]==board_list[7]==board_list[8]!='_'):
        return True
    if(board_list[0]==board_list[3]==board_list[6]!='_'):
        return True
    if(board_list[1]==board_list[4]==board_list[7]!='_'):
        return True
    if(board_list[2]==board_list[5]==board_list[8]!='_'):
        return True
    if(board_list[0]==board_list[4]==board_list[8]!='_'):
        return True
    if(board_list[2]==board_list[4]==board_list[6]!='_'):
        return True
    return False    
    
def end_game(board_list, turn):
    counter = 0
    play_game = True
    for i in board_list:
        if i=='_':
            counter +=1
    if(dooz(board_list)):
        play_game = False
        return (play_game, turn)
    elif(counter==0):
        play_game = False
        return (play_game, 'drow')
    else:
        play_game = True
        return (play_game, 'drow')
    
def print_winner(match_result):
    if match_result=='drow':
        print(match_result)
    elif match_result!='drow':
        print(f"winner is {match_result}")
    return 0
        
    
    




