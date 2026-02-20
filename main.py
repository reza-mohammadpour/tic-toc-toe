import functions

board_list = [ '_', '_', '_', '_', '_', '_', '_', '_', '_']
turn = 'x'
match_result = 'drow'
play_game = True

functions.print_game(board_list)
while (play_game):
    
    move = functions.get_move(board_list, turn)
    functions.move_to_list(board_list, turn, move)
    play_game, match_result = functions.end_game(board_list, turn)
    functions.print_game(board_list)
    turn = functions.say_turn(turn)        
            
        
functions.print_winner(match_result)