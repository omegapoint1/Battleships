from components import create_battleships
from components import initialise_board
from components import place_battleships
from components import display_board

def attack(coordinates, board, ships, mode="0", knownships="", playerships = {}):
    
    if board[coordinates[0]][coordinates[1]] != "None":
        temp = board[coordinates[0]][coordinates[1]]          
        #if the attack killed a ship, delete it
        ships[temp] -= 1
        if ships[temp] == 0:
            del(ships[temp])
        
        #remove already used positions
        new_knownships = []
        for i in range(len(knownships)):
            if board[knownships[i][0]][knownships[i][1]] != "None":
                new_knownships.append(knownships[i])
        knownships = new_knownships        
        board[coordinates[0]][coordinates[1]] = "None"
        
        if mode == "0":
            print("You have hit a", temp,"\n")
            return(True)
        else:
            print("Your",temp,"has been hit\n")
            return(knownships)


    else: 
        
        if mode=="0":
            print("You have missed\n")
            return(False)
        else:
            print("You have been missed\n")
            return(knownships)



    
def cli_coordinates_input():
    x=-1
    y=-1
    loop = True
    while loop == True:
        truecount = 0
        x = input("please enter the X coordinates for your shot\n")
        try: 
            x = int(x)
            if x<0 or x>9:
                print("x needs to be within range 0 to 9")
            else:
                truecount+=1
        except:
            print("x needs to be an integer")
            
        y = input("please enter the Y coordinates for your shot\n")    
        try: 
            y = int(y)
            if y<0 or y>9:
                print("y needs to be within range 0 to 9")
            else:
                truecount+=1
        except:
            print("y needs to be an integer")
        if truecount==2:
            loop = False
            
    coords = (x,y)
    return(coords)


def simple_game_loop():
    print("Hello and welcome to battleships")
    
    board = initialise_board()
    ships = create_battleships()
    board = place_battleships(board,ships)
    while len(ships) != 0:
        coords = cli_coordinates_input()
        attack(coords, board, ships, "0")
    print("Congratulations, you have won. Game over.")
        
if __name__ == "__main__":
    simple_game_loop()