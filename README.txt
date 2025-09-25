<README>

All basic components are fully completed:

The flask GUI is also fully completed.
Difficulty levels are also completed with easy and hard.

The difficulty selection/improved AI opponent is also completed with 2 difficulties, easy and hard.
Easy guesses randomly, whereas hard will guess randomly until it gets a hit, and then it will target that specific ship until its destroyed, and then it will go back to guessing randomly.

There is a starting screen where difficulty, board size, and placement modes for both player and AI ships are available.
If the player decides to place their ships custom, then the relevant flask GUI will enable them to do.

To run 'simple_game_loop':
 - execute 'game_engine.py'[all outputs are in the command line]

To run 'ai_opponent_game_loop':
 - execute 'mp_game_engine' [all outputs are in the command line]
Note: When reviewing this, it may be necessary to scroll up in the command line to see all the outputs due to the visualised board taking up so much space.


To run the flask GUI:
1 - run "main.py"
2 - open a web browser (only tested google chrome so preferably use that)
3 - go to URL http://localhost:5000
4 - game should be playable [all relevant outputs are in flask GUI, some unnecessary messages are in the command line]




Please Note: I modified both main.html and placement.html, as well as adding additional HTML files, so please make sure to use my included copy
Additionally there are duplicates of attack() and generate_attack() that are within main.py. This was necessary to make using global variables easier, 
however the original version of each function are in their intended locations and work as intended for simple_game_loop and ai_opponent_game_loop.

List of files:  
    gameover.html
    main.html
    placement.html
    setup.html
    components.py
    game_engine.py
    main.py
    mp_game_engine.py
    battleships.txt
    placement.json
    README.txt










































