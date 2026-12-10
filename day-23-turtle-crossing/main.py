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
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move, "Up")

game_is_on = True
while game_is_on:
    # Randomly generate cars at random intervals
    if random.randint(0, 6) == 0:
        car_manager.add_car()

    # Move all the cars at once
    car_manager.move_cars()

    # Check if the player has passed all the cars to trigger a level up
    if player.ycor() > 270:
        player.level_up()
        car_manager.level_up()
        scoreboard.level_up()

    # Check if player has crashed with any car
    for car in car_manager.cars:
        if player.distance(car) < 30:
            scoreboard.game_over()
            game_is_on = False

    time.sleep(0.05)
    screen.update()

screen.exitonclick()
