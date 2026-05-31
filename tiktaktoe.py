# 1-We need to print a board.
from IPython.display import clear_output

def display_board(board):
    clear_output()

    print(board[7] + '|' + board[8] + '|' + board[9])
    print('-----')
    print(board[4] + '|' + board[5] + '|' + board[6])
    print('-----')
    print(board[1] + '|' + board[2] + '|' + board[3])

board = [' ']*10



# 2-Take in player input.
def player_input():

    marker = ''

    while marker != 'X' and marker !='O':
        marker = input('Player1 choose X or O: ')
    player1 = marker

    if player1 == 'X':
        player2 = 'O'
    else:
        player2 = 'X'
    return(player1, player2)




# 3-Place their input on the board.
def place_marker(board, marker, position):
    board[position] = marker




# 4-Check if the game is won,tied, lost, or ongoing.
def check_win(board, marker):
    if (board[1] == marker and board[2] == marker and board[3] == marker) or \
        (board[4] == marker and board[5] ==marker and board[6] == marker) or \
        (board[7] == marker and board[8] ==marker and board[9] == marker) or \
        (board[1] == marker and board[4] ==marker and board[7] == marker) or \
        (board[2] == marker and board[5] ==marker and board[8] == marker) or \
        (board[3] == marker and board[6] ==marker and board[9] == marker) or \
        (board[1] == marker and board[5] ==marker and board[9] == marker) or \
        (board[3] == marker and board[5] ==marker and board[7] == marker):
        return True
    else:
        return False



#r 5-andomly decides which player goes first.
import random

def choose_first():
    pick = random.randint(1, 2)
    if pick == 1:
        return 'player1'
    else:
        return 'player2'


# 6-check if a space on the board is free.
def free_space(board, posiotion):
    if board[posiotion] == ' ':
        return True
    else:
        return False
    
    
# 7-check if the board is full.
def full_board_check(board):
    for i in range(1, 10):
        if free_space(board, i):
            return False
    return True


# 8-asks the player for their position choice.
def position_choice(board, marker):
    choice = 'Wrong'

    while choice not in ['1', '2', '3', '4', '5','6','7','8','9']:
        choice = input("Pick a position from 1 to 9: ")
        if choice in ['1', '2', '3', '4', '5','6','7','8','9']:
            if not free_space(board, int(choice)):
                print("Sorry, selected number is not free")
                choice = "wrong"

    return int(choice)


# 9-asks players if they want to play again.
def gameon_choice():
    choice = 'Wrong'

    while choice not in ['Y', 'N']:
        choice = input("Keep playing? (Y or N): ")

        if choice not in ['Y', 'N']:
            print("Sorry, I do not understand, please make choice Y or N")
        
    if choice == 'Y':
        return True
    else:
        return False

# 10-putting it all together into the actual game!
while True:
    board = [' '] * 10
    player_choose = player_input()
    go_first = choose_first()
    print(go_first + ' will go first')
    turn = go_first
    game_on = True
    while game_on:
        if turn == 'player1':
            display_board(board)
            position = position_choice(board, player_choose[0])
            place_marker(board, player_choose[0], position)
            winner = check_win(board, player_choose[0])
            if winner == True:
                display_board(board)
                print("Player 1 is winner")
                game_on = False
            elif full_board_check(board):
                display_board(board)
                print('It is tie')
                game_on = False
            else:
                turn = 'player2'
        elif turn == 'player2':
            display_board(board)
            position = position_choice(board, player_choose[1])
            place_marker(board, player_choose[1], position)
            winner = check_win(board, player_choose[1])
            if winner == True:
                display_board(board)
                print("Player2 is winner")
                game_on = False
            elif full_board_check(board):
                display_board(board)
                print('It is tie')
                game_on = False
            else:
                turn = 'player1'
    if not gameon_choice():
        break