from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 2
MOVE_INCREMENT = 2


class CarManager:

    def __init__(self):
        self.cars = []
        self.add_car()
        self.move_distance = STARTING_MOVE_DISTANCE


    def add_car(self):
        new_car = Turtle("square")
        new_car.penup()
        new_car.color(random.choice(COLORS))
        new_car.setheading(180)
        new_car.turtlesize(stretch_len=2)
        new_car.goto(320, random.randint(-220, 220))
        self.cars.append(new_car)

    def move_cars(self):
        for car in self.cars:
            car.forward(self.move_distance)

    def level_up(self):
        self.move_distance += MOVE_INCREMENT
