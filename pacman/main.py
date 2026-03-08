import turtle
from constants import SCREEN_WIDTH, SCREEN_HEIGHT,CELL_SIZE
import random
from randerer import wall, pallet, power_pallet, Uipen
from actors import Player

"""changes i made
1.removed parameter hints n,width,height:
2.removed _screen type anotation
3.used Standerd python argument syntax (= instead of : for default values)
"""


def init_screen():
    "initialize main  screen , and return it when called"
    # create a game screen and store it in a variable
    screen = turtle.Screen()
    # disable auto screen update
    screen.tracer(0)
    # set screen title
    screen.title("episode 1:pac-man in pyhton - setup")
    # set screeen size
    screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
    # set background color
    screen.bgcolor("black")
    # return the screen object
    return screen


def bind_controls(screen, player):
    "keyboard bindings for player controls"
    screen.listen()  # tells the screen to start listening for keyboard input
    screen.onkeypress(player.turn_up, "Up")
    # binds the up arrow key to the player's move_up method
    screen.onkeypress(player.turn_down, "Down")
    # binds the left arrow key to the player's move_left method
    screen.onkeypress(player.turn_left, "Left")
    # binds the right arrow key to the player's move_right method
    screen.onkeypress(player.turn_right, "Right")


def game_loop(screen, player, score_pen, lives_pen, pallet_pen, power_pallet_pen,player_start_x,player_start_y):
    """
   this is the game engine.
   keeps the game running and updates the screen at each frame
   to keep the game running we use an infinite loop
    """
    score_pen.write_score(player.score)
    lives_pen.write_lives(player.lives)
    #pallets check
    for (px,py), stamp_id in list(pallet_pen.stamps.items()):
        if player.distance(px, py) < CELL_SIZE / 2 and (px,py) != (player_start_x, player_start_y):
            pallet_pen.clearstamp(stamp_id)
            del pallet_pen.stamps[(px, py)]
            player.score += 2
        elif player.distance(px, py) < CELL_SIZE / 2 and (px,py) == (player_start_x, player_start_y):
            pallet_pen.clearstamp(stamp_id)
            del pallet_pen.stamps[(px, py)]
            # if the player is on the starting position and there is a pellet there, we don't want to remove it or increase the scor
    for (px,py), stamp_id in list(power_pallet_pen.stamps.items()):
        if player.distance(px, py) < CELL_SIZE / 2:
            power_pallet_pen.clearstamp(stamp_id)
            del power_pallet_pen.stamps[(px, py)]
            player.score += 50
            player.move_speed += 3
            screen.ontimer(player.reset_speed, 3000)
    player.move()  # move the player at each frame
    player.check_wall_collision()  # check for wall collision at each frame
    # update screen
    screen.update()
    # calls the game_loop function again after a short delay (100 milliseconds in this case) to create a continuous game loop
    screen.ontimer(lambda: game_loop(screen, player, score_pen,
                   lives_pen, pallet_pen, power_pallet_pen,player_start_x,player_start_y), 1000//60)


def main():
    """
    this is the function that starts the game,it sets everything runningup - the screen,the players abd level.
    after setting up , it kicks off the game loop where things move nad interact.
    """
    # screen initialization function call
    screen = init_screen()
    wall_pen = wall()
    pallet_pen = pallet()
    power_pallet_pen = power_pallet()
    ui_pen = Uipen()
    score_pen = Uipen()
    lives_pen = Uipen()
    # calling the draw method of each pen class to draw the maze level on the screen
    wall_pen.draw()
    # store the coordinates of the walls in a variable to pass it to the player class for collision detection
    walls = wall_pen.walls
    pallet_pen.draw()
    power_pallet_pen.draw()
    ui_pen.draw_ui_area()
    # player initialization on random position
    player_start_coor = random.choice(pallet_pen.pellets)
    player_start_x = player_start_coor[0]
    player_start_y = player_start_coor[1]
    # create pacman
    player = Player(walls)
    player.goto(player_start_x, player_start_y)
    bind_controls(screen, player)
    # moving things
    game_loop(screen, player, score_pen, lives_pen,
              pallet_pen, power_pallet_pen,player_start_x,player_start_y)
    # keep the window open
    screen.mainloop()


# this makes sure the game only starts when this script is run directly, and not when imported as a module in another script.
if __name__ == "__main__":
    main()
