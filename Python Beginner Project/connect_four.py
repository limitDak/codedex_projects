import random as rd, numpy as np

connect_four_board = np.array([])
player_won = False
computer_won = False
board_full = False
board_C = 7
board_R = 6

# Board Functions

def create_board():
    global connect_four_board 

    connect_four_board= np.array([
        ['⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️'],
        ['⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️'],
        ['⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️'],
        ['⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️'],
        ['⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️'],
        ['⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️', '⚪️']
    ]) 
    print('Welcome to Connect Four!\n')
    print_board(connect_four_board)
    
    
def print_board(current_board):
    global player_won
    global computer_won

    # prevent from printing after someone has won the game
    if player_won or computer_won:
        return

    for row in current_board:
        print(*row, sep="  |  ")
    print()

# Logic for checking if piece is valid

def check_piece_validity(column, piece):
    global connect_four_board

    current_locations = get_available_locations(connect_four_board)
    row_placement = get_next_available_row(connect_four_board, column)

    # Confirm Player chooses an available column
    if row_placement == None:
        print('Not an available column.') 
        while (row_placement == None):
            print('Please choose another column:\n')
            column = int(input())
            row_placement = get_next_available_row(connect_four_board, column)

    for i in range(len(current_locations)):
        if (column - 1) == current_locations[i]:
            print('Dropping Piece...\n')
            drop_piece(connect_four_board, row_placement, (column - 1), piece)
            break
        

def get_available_locations(current_board):
    available_locations = []
    
    for col in range(board_C):
        if(is_available_location(current_board, col)):
            available_locations.append(col)
    
    return available_locations

def is_available_location(current_board, column):
    for row in range(board_R):
        if current_board[row][column] == '⚪️':
            return True
    return False

def get_next_available_row(current_board, column):
    for row in range(board_R - 1, -1, -1):
        if current_board[row][column - 1] == '⚪️':
            return row
        

def drop_piece(current_board, row, column, piece):
    current_board[row][column] = piece

# Check win conditions

def check_board():
    global connect_four_board
    global board_full
    global player_won
    global computer_won

    # If board is full, end the game
    locations_left = get_available_locations(connect_four_board)
    if not locations_left:
        print('Board is full!')
        board_full = True

    # Win condition horizontal
    for row in range(board_R):
        for col in range(4):
            if connect_four_board[row][col] == connect_four_board[row][col + 1] == connect_four_board[row][col + 2] == connect_four_board[row][col + 3]:
                if connect_four_board[row][col] == '⚪️':
                    continue
                elif connect_four_board[row][col] == '🟡':
                    player_won = True
                    print('The player has won!')
                    break
                elif connect_four_board[row][col] == '🔴':
                    computer_won = True
                    print('🤖 - Haha human! I have won!')
                    break

    # Win condition vertical
    for col in range(board_C):
        for row in range(3):
            if connect_four_board[row][col] == connect_four_board[row + 1][col] == connect_four_board[row + 2][col] == connect_four_board[row + 3][col]:
                if connect_four_board[row][col] == '⚪️':
                    continue
                elif connect_four_board[row][col] == '🟡':
                    player_won = True
                    print('The player has won!')
                    break
                elif connect_four_board[row][col] == '🔴':
                    computer_won = True
                    print('🤖 - Haha human! I have won!')
                    break
    
    # Win condition pos-diagonal
    for col in range(board_C - 3):
        for row in range(board_R - 3):
            if connect_four_board[row][col] == connect_four_board[row + 1][col + 1] == connect_four_board[row + 2][col + 2] == connect_four_board[row + 3][col + 3]:
                if connect_four_board[row][col] == '⚪️':
                    continue
                elif connect_four_board[row][col] == '🟡':
                    player_won = True
                    print('The player has won!')
                    break
                elif connect_four_board[row][col] == '🔴':
                    computer_won = True
                    print('🤖 - Haha human! I have won!')
                    break
    
    # Win condition negative-diagonal
    for col in range(board_C - 3):
        for row in range(3, board_R):
            if connect_four_board[row][col] == connect_four_board[row - 1][col + 1] == connect_four_board[row - 2][col + 2] == connect_four_board[row - 3][col + 3]:
                if connect_four_board[row][col] == '⚪️':
                    continue
                elif connect_four_board[row][col] == '🟡':
                    player_won = True
                    print('The player has won!')
                    break
                elif connect_four_board[row][col] == '🔴':
                    computer_won = True
                    print('🤖 - Haha human! I have won!')
                    break

# Computer / Player Turn logic

def player_turn():
    user_column = int(input('\nEnter a number 1 - 7\n'))
    check_piece_validity(user_column, '🟡')
    print_board(connect_four_board)   
    check_board()

def computer_turn():
    global connect_four_board
    global player_won

    if player_won:
        return

    print('\n🤖 - Beep Boop ... Selecting an option ...')
    current_options = get_available_locations(connect_four_board)
    computer_selection = rd.choice(current_options) + 1
    print('🤖 - I\'ve selected column: ' + str(computer_selection))
    check_piece_validity(computer_selection, '🔴')
    print_board(connect_four_board)
    check_board()


create_board()

while ((not player_won) and (not computer_won) and (not board_full)):
    player_turn() 
    computer_turn()
    