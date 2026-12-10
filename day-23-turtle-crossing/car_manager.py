from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:

    def __init__(self):
        self.cars = []
        self.add_car()


    def add_car(self):
        new_car = Turtle("square")
        new_car.color(random.choice(COLORS))
        new_car.setheading(180)
        new_car.turtlesize(stretch_len=2)
