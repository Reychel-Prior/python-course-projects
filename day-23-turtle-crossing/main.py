import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()

screen.listen()
screen.onkey(player.move, "Up")

game_is_on = True
while game_is_on:
    # Randomly generate cars at random intervals
    if random.randint(0, 4) == 0:
        car_manager.add_car()

    # Move all the cars at once
    car_manager.move_cars()

    # Check if the player has passed all the cars to trigger a level up
    if player.ycor() > 270:
        player.level_up()
        car_manager.level_up()

    time.sleep(0.05)
    screen.update()

# Note to self: this creates problems somehow, check it later (TODOs)
# TODO: 3. Create level up system
# Check when the player is at the top of the screen
# Make the cars go faster when that happens

# TODO: 4. Add Game over sequence
# Check if the player has touched any car
# Stop the game when game over

# TODO: 5. Set up scoreboard
# Put score at the top of the screen
# Put "Game Over" when player dies