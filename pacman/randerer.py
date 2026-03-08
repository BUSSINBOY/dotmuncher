import turtle
from mazes import calculate_maze_data,maze_level_1
from constants import CELL_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT

class Pen(turtle.Turtle):
    "this class is responsible for drawing the maze level on the screen"
    def __init__(self):
        super().__init__()#tells to run parent class constructor to initialize the turtle object
        self.hideturtle() #hides the turtle cursor >
        self.penup() 
        self.color("silver")#lifts the pen up so it doesnt draw when moving to the starting position
        self.speed(0) #sets the turtle speed to the fastest so it draws the maze
        self.walls, self.pellets, self.power_pellets = calculate_maze_data(maze_level_1) #each stores coordinates of the walls,pellets and power pellets in the maze level 1 that is to be drawn on the screen

class wall(Pen):
    "this class is responsible for drawing the walls of the maze level on the screen"
    def __init__(self):
        super().__init__() #tells to run parent class constructor to initialize the turtle object
        self.color("white") #sets the pen color to blue for drawing walls
        self.shape("square") #sets the shape of the turtle to square for drawing walls
        self.shapesize(1.2) 
        self.fillcolor("dodger blue")#stretches the shape to make it look like a wall block
    def draw(self):
        "this method draws the walls of the maze level on the screen"
        for x,y in self.walls: #iterates over each wall coordinates in the walls list
            self.goto(x,y) #moves the turtle to the wall coordinates
            self.stamp() #stamps the turtle shape at the current position to draw a wall block

class pallet(Pen):
    "this class is responsible for drawing the pellets of the maze level on the screen"
    def __init__(self):
        super().__init__() #tells to run parent class constructor to initialize the turtle object
        self.pencolor("white") #sets the pen color to white for drawing pellets
        self.shape("circle") #sets the shape of the turtle to circle for drawing pellets
        self.shapesize(0.35,0.35) #stretches the shape to make it look like a small pellet
        self.fillcolor("gold") #sets the fill color to white for drawing pellets
        self.stamps={} #this dictionary will store the stamps of the pellets on the screen with their coordinates as keys and stamp ids as values to be able to delete them when pacman eats them
    def draw(self):
        "this method draws the pellets of the maze level on the screen"
        for x,y in self.pellets: #iterates over each pellet coordinates in the pellets list
            self.goto(x,y) #moves the turtle to the pellet coordinates
            stamp_id=self.stamp() # conatin id of each pallet #stamps the turtle shape at the current position to draw a pellet block
            self.stamps[(x,y)]=stamp_id #stores the stamp id of the pellet in the stamps dictionary with its coordinates as key
class power_pallet(Pen):
    "this class is responsible for drawing the power pellets of the maze level on the screen"
    def __init__(self):
        super().__init__() #tells to run parent class constructor to initialize the turtle object
        self.pencolor("white") #sets the pen color to white for drawing power pellets
        self.shape("circle") #sets the shape of the turtle to circle for drawing power pellets
        self.shapesize(0.8,0.8) #stretches the shape to make it look like a big pellet
        self.fillcolor("chartreuse") #sets the fill color to red for drawing power pellets
        self.stamps={} #this dictionary will store the stamps of the power pellets on the screen with their coordinates as keys and stamp ids as values to be able to delete them when pacman eats them
    def draw(self):
        "this method draws the power pellets of the maze level on the screen"
        for x,y in self.power_pellets: #iterates over each power pellet coordinates in the power_pellets list
            self.goto(x,y) #moves the turtle to the power pellet coordinates
            stamp_id=self.stamp() #stamps the turtle shape at the current position to draw a power pellet block
            self.stamps[(x,y)]=stamp_id #stores the stamp id of the power pellet in the stamps dictionary with its coordinates as key

class Uipen(Pen):
    "ui drawing"
    def __init__(self):
        super().__init__() #tells to run parent class constructor to initialize the turtle object
        self.font=("courier",30,"normal") #sets the font for drawing the score and lives

    def draw_ui_area(self):
        "this method draws the ui area at the top of the screen to display the score and lives"
        self.pensize(2)
        x=0.9*SCREEN_WIDTH/2
        top_y=0.98*SCREEN_HEIGHT/2
        bottom_y=top_y-1.5*CELL_SIZE
        self.goto(x,top_y)
        self.pendown()
        self.goto(-x,top_y)
        self.goto(-x,bottom_y)
        self.goto(x,bottom_y)
        self.goto(x,top_y)
    
    def write_score(self,score):
        "this method writes the score on the screen"
        self.clear() #clears the previous score from the screen
        msg=f"Score: {score}" #creates the score message to be displayed
        self.goto(-0.7*SCREEN_WIDTH/2,SCREEN_HEIGHT/2-2*CELL_SIZE) #moves the turtle to the position where the score should be displayed
        self.write(msg,False,"left",self.font) #writes the score message on the screen with the specified font and alignment

    def write_lives(self,lives):
        "this method writes the lives on the screen"
        msg=f"Lives: {lives}" #creates the lives message to be displayed
        self.goto(0.7*SCREEN_WIDTH/2,SCREEN_HEIGHT/2-2*CELL_SIZE) #moves the turtle to the position where the lives should be displayed
        self.write(msg,False,"right",self.font) #writes the lives message on the screen with the specified font and alignment
