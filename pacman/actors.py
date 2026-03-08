""" contails the classes for all the actors in the game 
like pacman, ghosts, walls, pellets and power pellets"""
import turtle
from constants import CELL_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_MOVE_SPEED

class Actor(turtle.Turtle):
    "Actor genral bluprint"
    def __init__(self):
        super().__init__() #tells to run parent class constructor to initialize the turtle object
        self.hideturtle() #lifts the pen up so it doesnt draw when moving to the starting position
        self.speed(0)
        self.penup()
    def get_heading(self):
        
        return round(self.heading())
        
class Player(Actor):
    "pac-man player class"
    def __init__(self,walls):
        super().__init__() 
        self.showturtle()#tells to run parent class constructor to initialize the turtle object
        self.shape("circle")#sets the shape of the turtle to circle for drawing pacman
        self.pencolor("white") #sets the pen color to white for drawing pacman
        self.fillcolor("yellow") #sets the color of the turtle to yellow for drawing pacman
        self.shapesize(1.4) #stretches the shape to make it look like pacman
        self.state="stop"
        self.move_speed=PLAYER_MOVE_SPEED
        self.lives=3
        self.score=0
        self.walls=walls

    def move(self):
        "this method moves the player in the direction of its current state"
        if self.state!="stop":
            self.forward(self.move_speed)
        #screen wrapround
        if round(self.ycor()) > SCREEN_HEIGHT / 2-2*CELL_SIZE:
            self.sety(-SCREEN_HEIGHT / 2)
        elif round(self.ycor()) < -SCREEN_HEIGHT / 2:
            self.sety(SCREEN_HEIGHT / 2 -2 *CELL_SIZE)
        elif round(self.xcor()) < -SCREEN_WIDTH / 2:
            self.sety(SCREEN_WIDTH / 2 -2 *CELL_SIZE)
        elif round(self.xcor()) > SCREEN_WIDTH / 2:
            self.sety(-SCREEN_WIDTH / 2)

    def check_wall_collision(self):
        "this method checks if the player collides with any wall and if it does it stops the player from moving in that direction"
        round_x=round(self.xcor())
        round_y=round(self.ycor())
        heading=self.get_heading()
        half_cell=round(CELL_SIZE / 2)

        for x,y in self.walls:#iterate over the coordinates of the walls and check if the player is colliding with any wall
            dx=round_x - x
            dy=round_y - y
            if heading ==0:#moving right
                if -half_cell<dx +half_cell<half_cell and -half_cell<=dy<=half_cell:
                    self.setx(x - CELL_SIZE)
                    self.state="stop"
                elif -half_cell<dx +half_cell<half_cell and dy >half_cell and abs(dy) < CELL_SIZE:
                    self.sety(y+ CELL_SIZE)
                elif -half_cell<dx +half_cell<half_cell and dy <-half_cell and abs(dy) < CELL_SIZE:
                    self.sety(y- CELL_SIZE)


            elif heading ==180:#moving left
                if -half_cell<dx -half_cell<half_cell and -half_cell<=dy<=half_cell:
                    self.setx(x + CELL_SIZE)
                    self.state="stop"
                elif -half_cell<dx -half_cell<half_cell and dy >half_cell and abs(dy) < CELL_SIZE:
                    self.sety(y+ CELL_SIZE)
                elif -half_cell<dx -half_cell<half_cell and dy <-half_cell and abs(dy) < CELL_SIZE:
                    self.sety(y- CELL_SIZE)


            elif heading ==90:#moving up
                if -half_cell<=dx<=half_cell and -half_cell<dy + half_cell<half_cell:
                    self.sety(y - CELL_SIZE)
                    self.state="stop"
                elif dx >half_cell and abs(dx) < CELL_SIZE and -half_cell<dy + half_cell<half_cell:
                    self.setx(x+ CELL_SIZE)
                elif dx <-half_cell and abs(dx) < CELL_SIZE and -half_cell<dy + half_cell<half_cell:
                    self.setx(x- CELL_SIZE)


            elif heading ==270:#moving down
                if -half_cell<=dx<=half_cell and -half_cell<dy - half_cell<half_cell:
                    self.sety(y + CELL_SIZE)
                    self.state="stop"
                elif dx >half_cell and abs(dx) < CELL_SIZE and -half_cell<dy - half_cell<half_cell:
                    self.setx(x+ CELL_SIZE)
                elif dx <-half_cell and abs(dx) < CELL_SIZE and -half_cell<dy - half_cell<half_cell:
                    self.setx(x- CELL_SIZE) 
                    
    
    def turn_right(self):
        "this method turns the player to the right"
        self.setheading(0)
        self.state="move"

    def turn_left(self):
        "this method turns the player to the right"
        self.setheading(180)
        self.state="move"
        
    def turn_up(self):
        "this method turns the player to the right"
        self.setheading(90)
        self.state="move"

    def turn_down(self):
        "this method turns the player to the right"
        self.setheading(270)
        self.state="move"
    def reset_speed(self):
        "this method resets the player's speed to the default speed after eating a power pellet"
        self.move_speed=PLAYER_MOVE_SPEED