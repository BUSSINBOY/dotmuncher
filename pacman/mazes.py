"""
this file contains the different mazes level 
and the function that calculates ,score and returns ths coordinates
for the walls and pellets in the maze
x=walls
.=pellets
o=power pellets
"""
from constants import (MAZE_GRID_RoWS, MAZE_GRID_COLUMNS,
                       CELL_SIZE, MAx_LEVEL_START_x, MAx_LEVEL_START_Y)
# maze level must have rows = grid rows - 2 ( 2 is to leaves space for scoring text) and columns = grid columns
maze_level_1 = [
    "xxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxx",
    "x..............................ox",
    "x.xxx.xxx.xxxxxx.xxxxxx.xxx.xxx.x",
    "x.x x.x x.x    x.x    x.x x.x x.x",
    "x.xxx.x x.xxxxxx.xxxxxx.x x.xxx.x",
    "x.....xxx.x....x.x....x.xxx.....x",
    "xxxxx.......xx.x.x.xx.......xxxxx",
    "x.....xxxxx...........xxxxx.....x",
    "x.xxx.......xxxxxxxxx.......xxx.x",
    "x.....xxxxx...........xxxxx.....x",
    "x.xxx...o...xxxx.xxxx.......xxx.x",
    "x.x x.xxxxx.x  x.x  x.xxxxx.x x.x",
    "x.x x.x   x.x  x.x  x.x   x.x x.x",
    "x.x x.x   x.x  x.x  x.x   x.x x.x",
    "x.x x.xxxxx.x  x.x  x.xxxxx.x x.x",
    "x.xxx.......xxxx.xxxx...o...xxx.x",
    "x.....xxxxx...........xxxxx.....x",
    "x.xxx.......xxxxxxxxx.......xxx.x",
    "x.....xxxxx...........xxxxx.....x",
    "xxxxx.......xx.x.x.xx.......xxxxx",
    "x.....xxx.x....x.x....x.xxx.....x",
    "x.xxx.x x.xxxxxx.xxxxxx.x x.xxx.x",
    "x.x x.x x.x    x.x    x.x x.x x.x",
    "x.xxx.xxx.xxxxxx.xxxxxx.xxx.xxx.x",
    "xo..............................x",
    "xxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxx",
]


def calculate_maze_data(maze_level):
    "Setup maze level"
    walls = []
    pellets = []
    power_pellets = []
    # iterate over each row of maze level
    for row in range(MAZE_GRID_RoWS):
        for column in range(MAZE_GRID_COLUMNS):
            #store the coordinates of the charcters [row][column] in the maze level
            character = maze_level[row][column]
            #row count starts from 0-25(not 26)
            #following x , y formulas consider position when  starting to count from 0
            character_x = MAx_LEVEL_START_x + CELL_SIZE * column
            character_y = MAx_LEVEL_START_Y - CELL_SIZE *row 
            #if charcter ="x"-wall,append the coordinates of that wall to the walls list
            if character == "x":
                walls.append((character_x, character_y))
            #if charcter =".",append the coordinates of that pellet to the pellets list
            elif character == ".":
                pellets.append((character_x, character_y))
            #if charcter ="o"-power pellet,append the coordinates of that power pellet to the power_pellets list
            elif character == "o":
                power_pellets.append((character_x, character_y))
                #returns the list with all the coordinates.
                #this allows us later to get this data in other files and stor it as a variable
    return walls, pellets, power_pellets 