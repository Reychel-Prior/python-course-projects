import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

# Note to self: this creates problems somehow, check it later (TODOs)
# TODO: 1. Create player behaviour
# Make the player move only with "up" key

# TODO: 2. Create the car behaviour
# Make a single car
# Make a bunch of random colored cars
# Make them spawn and go to the left indefinitely

# TODO: 3. Create level up system
# Check when the player is at the top of the screen
# Make the cars go faster when that happens

# TODO: 4. Add Game over sequence
# Check if the player has touched any car
# Stop the game when game over

# TODO: 5. Set up scoreboard
# Put score at the top of the screen
# Put "Game Over" when player dies