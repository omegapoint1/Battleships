def initialise_board(size=10):
    board = []
    for i in range(size):
        board.append([])
        for j in range(size):
            board[i].append("None")
    return(board)


def create_battleships(filename="battleships.txt"):
    file = open(filename)
    ships = {}
    for line in file:
        var = line.split(":")
        ships[str(var[0])]=int(var[1])
    return(ships)

def place_battleships(board, ships, algorithm= "simple", mode="0", playerships={}, jsondata = None):
    import random
    import json
    from random import randint
    testedLocations = []
    for i in range((len(board))**2):
        testedLocations.append(i)
        
    pointY = 0
    for name in ships:
        
        if mode!="0":
            playerships[name] = []
        
        fitted = False
        if algorithm=="random":
            while fitted == False:
                # Check if there are still tested locations to pick from
                if not testedLocations:
                    print("Ship unable to be placed due to space constraints.")
                    break
                # Pick random position from a 1D representation of the 2D board array
                position = random.choice(testedLocations)
                
                # Convert that point into usable 2D coordinates
                pointX = int(position % len(board))
                pointY = int((position - pointX) / len(board))
                
                # Choosing a random orientation
                upOrDown = randint(1, 2)
                
                # Testing placement
                k = 0
                valid = True
                while k < ships[name] and valid == True:
                    if pointX >= len(board) or pointY >= len(board) or board[pointX][pointY] != "None":
                        valid = False
                    
                    if upOrDown == 1:
                        pointX += 1
                    else:
                        pointY += 1
                    
                    k += 1
                
                # If placement is valid, place the battleship
                if valid == True:
                    pointX = int(position % len(board))
                    pointY = int((position - pointX) / len(board))
                    k = 0
                    while k < ships[name]:
                        if mode != "0":
                            coords = [pointX, pointY]
                            playerships[name].append(coords)
                        
                        board[pointX][pointY] = name
                        if upOrDown == 1:
                            pointX += 1
                        else:
                            pointY += 1
                        k += 1
                    fitted = True
                elif valid == False:
                    testedLocations.remove(position)
                    
                if len(testedLocations) == 0:
                    fitted = True
                    print("Ship unable to be placed due to space constraints.")
                    
        elif algorithm=="simple":
            pointX = 0
            k = 0
            while k < ships[name]:
                if mode != "0":
                    coords = [pointY, pointX]
                    playerships[name].append(coords)
                board[pointY][pointX] = name
                pointX += 1
                k += 1
            pointY += 1
        
    if algorithm=="custom":
        data = jsondata
        if jsondata == None:
            file = open('placement.json')
            data = json.load(file)
        
        keys = list(data.keys())
        for k in range(len(data)):
            name = keys[k]
            
            if mode!="0":
                playerships[name] = []
        
            shiplength = ships[name]
            
            pointX = int(data[name][0])
            pointY = int(data[name][1])
            direction = data[name][2]
            
            for p in range(shiplength):
                if mode != "0":
                    coords = [pointY, pointX]
                    playerships[name].append(coords)
                board[pointY][pointX] = name
                if direction == "h":
                    pointX += 1
                else:
                    pointY += 1
                    
    return(board)


def display_board(board):
    print("Your Board:")
    for i in range(len(board)):
        row = []
        for j in range(len(board)):
            if board[i][j]=="None":
                row.append("□")
            else:
                row.append("■")
        row = "".join(row)
        print(row)
        