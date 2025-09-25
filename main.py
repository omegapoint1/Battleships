from flask import Flask, render_template, jsonify, request
from components import initialise_board
from components import create_battleships
from components import initialise_board
from components import place_battleships
from mp_game_engine import create_untested_positions
from flask import redirect

app = Flask(__name__)

def generate_attack(board, difficulty, playerships=None):
    global untested_positions
    global knownships
    import random
    
    if knownships == None:
        knownships = []
    if playerships == None:
        playerships = {}
        
    #hard mode
    if difficulty == "Hard":
        
        #if there are still known ships:
        if len(knownships) != 0: 
            coords = knownships[0]
            return(coords)
                
        #if there are no known ships
        else: 
            
            #pick a random ship
            position = random.choice(untested_positions)
            x = position % len(board)
            y = position // len(board)
            coords = (y, x)

            return(coords) 
    #easy mode:
    else:
        #pick a random ship
        position = random.choice(untested_positions)
        x = position % len(board)
        y = position // len(board)
        coords = (y, x)

        return(coords)
    
    
    
    
def attack(coordinates, board, ships, mode="0", playerships = {}):
    global untested_positions
    global knownships, hitcoords
    position = coordinates[0]*len(board) + coordinates[1]
    #player attack mode
    if mode=="0":
        #if hit
        if board[coordinates[0]][coordinates[1]] != "None":
            #temp variable
            name = board[coordinates[0]][coordinates[1]]
            
            #clear the board position
            board[coordinates[0]][coordinates[1]] = "None"
            
            #if the attack killed a ship, delete it
            ships[name] -= 1
            if ships[name] == 0:
                del(ships[name])
                
            #output
            hitcoords.append(position)
            return(True)
            
        #if miss
        else:
            return(False)
            
    #ai attack mode
    elif mode=="1":
        
        #if hit
        if board[coordinates[0]][coordinates[1]] != "None":
            
            #temp variable
            name = board[coordinates[0]][coordinates[1]]
            
            #clear the board position
            board[coordinates[0]][coordinates[1]] = "None"
            
                
                
            #if theres no current ship being targetted
            if len(knownships)==0:
                #fill knownships with coordinates
                knownships = playerships.get(name)
                
            #if the attack killed a ship, delete it
            ships[name] -= 1
            if ships[name] == 0:
                del(ships[name])
                
            #remove already used positions
            new_knownships = []
            for i in range(len(knownships)):
                if board[knownships[i][0]][knownships[i][1]] != "None":
                    new_knownships.append(knownships[i])
            knownships = new_knownships
                
            untested_positions.remove(position)
            return(knownships)
        #if miss
        else:
            untested_positions.remove(position)
            return(knownships)
    
def web_GUI_opponent_game_loop():
    global runfirst
    runfirst = 0
    global knownships
    knownships = []
    
    @app.route('/start_game', methods=['GET'])
    def start_game():
        global runfirst, board1, board2, ships1, ships2, difficulty, players, playerships, untested_positions, knownships, difficulty, untested_positions1, hitcoords, boardconfig, player_ships_placement
        if player_ships_placement=='custom':
            board1 = place_battleships(board1, ships1, 'custom', 1, playerships, boardconfig)
            print(playerships)
        #jsonify({"message": "Board received successfully!"}), 200
            
        return render_template('main.html', player_board=board1), 200
    
    
    
    @app.route('/initialisation', methods=['GET', 'POST'])
    def initialiser():
        if request.method == 'POST':
            global runfirst, board1, board2, ships1, ships2, difficulty, players, playerships, untested_positions, knownships, difficulty, untested_positions1, hitcoords, boardconfig, player_ships_placement
            #player1 is real, player2 is ai by default
            print("Hello and welcome to multiplayer battleships")
            difficulty = request.form.get('difficulty')
            print(difficulty)
            player_ships_placement = request.form.get('player_ships_placement')
            ai_ships_placement= request.form.get('ai_ships_placement')
            
            size = request.form.get('board_size')
            size = int(size)
            
            boardconfig = {}
            
            hitcoords = []
            playerships = {}
            players = {"player1":[], "player2":[]}
            
            board1 = initialise_board(size)
            board2 = initialise_board(size)
            ships1 = create_battleships()
            ships2 = create_battleships()
            
            board2 = place_battleships(board2, ships2, ai_ships_placement)
            untested_positions = create_untested_positions(board1)
            untested_positions1 = create_untested_positions(board2)
            
            if player_ships_placement=='custom':
                return redirect('/placement')
            else:
                #also creates playerships
                board1 = place_battleships(board1, ships1, player_ships_placement, 1, playerships)
                print(playerships)
                return redirect('/start_game')
        
        elif request.method == 'GET':
            print("git")
            
            
    @app.route('/placement', methods=['GET', 'POST'])
    def placement_interface():
        global runfirst
        global playerships
        if request.method == 'GET':
            return render_template('placement.html', ships = ships1, board_size = len(board2))

        elif request.method == 'POST':
            global boardconfig
            boardconfig = request.get_json()
            return jsonify({'message': 'Received'}), 200    

    @app.route('/game_over', methods=['GET'])
    def game_over():
        global win
        if request.method == 'GET':
            return render_template('gameover.html', win=win)

    @app.route('/', methods=['GET'])
    def root():
        if request.method == 'GET':
            return render_template('setup.html')

    @app.route('/attack', methods=['GET'])
    def attack1():
        global knownships
        global untested_positions
        if request.method == 'GET':
            x = int(request.args.get('x'))
            y = int(request.args.get('y'))
            coords =  [x,y]
            position = coords[0]*len(board1) + coords[1]
            if position in untested_positions1:
                untested_positions1.remove(position)
                #run the players attack
                output =  attack(coords, board2, ships2, "0")
                
                #generate the AIs attack
                coords0 = generate_attack(board1, difficulty, playerships)
                
                #run the AIs attack
                knownships = attack(coords0, board1, ships1, "1", playerships)
                #invert the coordinates, worked this out via trial and error idk why I have to do this
                coords[0] = coords0[1]
                coords[1] = coords0[0]
                global win
                if len(ships2) == 0:
                    win = True
                    return jsonify({'finished': "Congratulations! You have Won and sunk all of your enemies battleships"})
                elif len(ships1) == 0:
                    win = False
                    return jsonify({'finished': "You have failed. All of your ships have been destroyed."})
                else:
                    return jsonify({'hit':output, 'AI_Turn': coords})
            else:
                
                if len(ships2) == 0:
                    return jsonify({'finished': "Congratulations! You have Won and sunk all of your enemies battleships"})
                elif len(ships1) == 0:
                    return jsonify({'finished': "You have failed. All of your ships have been destroyed."})
                else:
                    if position in hitcoords:
                        output = True
                    else:
                        output = False
                    
                    return(jsonify({'hit':output, 'output': 'Position has already been attacked'}))
                
    app.run()

if __name__ == "__main__":    
    web_GUI_opponent_game_loop()