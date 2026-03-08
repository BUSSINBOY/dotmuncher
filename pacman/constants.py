"""
contains all constant global variables
contsants variables that dont change throughout the program
notd with uppercase letters
"""
# grid size
CELL_SIZE = 30
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 652
GRID_RoWS = SCREEN_HEIGHT // CELL_SIZE
GRID_COLUMNS = SCREEN_WIDTH // CELL_SIZE
RoW_MARGIN = (SCREEN_HEIGHT - (CELL_SIZE *GRID_RoWS )) / 2
CoLUMN_MARGIN = (SCREEN_WIDTH - (CELL_SIZE*GRID_COLUMNS )) / 2
# our full screen grid  is 28 x 33 , this leaves
# a margin of 5 on each side of the hoeizontal and verticle axis
# the 2 top rows will be used to display score and other game data
MAZE_GRID_RoWS = GRID_RoWS - 2
MAZE_GRID_COLUMNS = GRID_COLUMNS
# we need to calculate the start position for the maze level considering
# to execute the top 2 rows, wegoing to start from the top left coordinate
# and will finish at the bottom right coordinate of the maze grid
MAx_LEVEL_START_x = (-SCREEN_WIDTH / 2) + CoLUMN_MARGIN + CELL_SIZE / 2
MAx_LEVEL_START_Y = (SCREEN_HEIGHT / 2) - RoW_MARGIN - CELL_SIZE / 2 - (2 * CELL_SIZE)
#PLAYER PARAMETERS
PLAYER_MOVE_SPEED = 5
"""
CELL_SIZE = 23
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 652
GRID_RoWS = SCREEN_HEIGHT // CELL_SIZE
GRID_COLUMNS = SCREEN_WIDTH // CELL_SIZE
RoW_MARGIN = (SCREEN_HEIGHT - (CELL_SIZE * GRID_RoWS)) / 2
CoLUMN_MARGIN = (SCREEN_WIDTH - (CELL_SIZE * GRID_COLUMNS)) / 2
MAZE_GRID_RoWS = 26
MAZE_GRID_COLUMNS = 33
MAx_LEVEL_START_x = (-SCREEN_WIDTH / 2) + CoLUMN_MARGIN + CELL_SIZE / 2
MAx_LEVEL_START_Y = (SCREEN_HEIGHT / 2) - RoW_MARGIN - CELL_SIZE / 2 - (2 * CELL_SIZE)
PLAYER_MOVE_SPEED = 5
"""