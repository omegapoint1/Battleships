import components
from components import create_battleships
from components import initialise_board
from components import place_battleships
from components import display_board
from game_engine import cli_coordinates_input
from game_engine import attack
import game_engine
players = {}
def generate_attack(board, untested_positions, difficulty = "easy", knownships=None, playerships=None):
    import random
    if knownships == None:
        knownships = []
    if playerships == None:
        playerships = {}
        
    position = random.choice(untested_positions)
    x = int(position % len(board))
    y = int((position-x) / len(board))
    coords = (x,y)
    untested_positions.remove(position)
    return(coords)

def create_untested_positions(board):
    untested_positions = []
    for i in range((len(board))**2):
        untested_positions.append(i)
    return(untested_positions)

def ai_opponent_game_loop():
    
    print("Hello and welcome to multiplayer battleships")
    #player1 is real, player2 is ai by default
    board1 = initialise_board()
    board2 = initialise_board()
    ships1 = create_battleships()
    ships2 = create_battleships()
    board1 = place_battleships(board1, ships1, 'custom')
    board2 = place_battleships(board2, ships2, 'random')
    playername = input("please enter your username:\n")
    players = {playername:[board1, ships1], "player2(AI)":[board2, ships2]}
    testedLocations = []
    for i in range((len(board1))**2):
        testedLocations.append(i)
        
    untested_positions = create_untested_positions(board1)
        
    while len(ships1) != 0 and len(ships2) != 0 :
        coords = cli_coordinates_input()
        
        attack(coords, board2, ships2, "0")
        
        coords = generate_attack(board1, untested_positions)
        
        attack(coords, board1, ships1, "3")
        
        display_board(board1)
        
    if len(ships1) != 0:
        print("Congratulations! You have Won and sunk all of your enemies battleships")
    else:
        print("You have failed. All of your ships have been destroyed.")
        
if __name__ == "__main__":
    ai_opponent_game_loop()