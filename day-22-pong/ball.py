from turtle import Turtle

MOVE_DISTANCE = 10

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.direction_x = 1
        self.direction_y = 1
        self.shape("circle")
        self.color("white")
        self.penup()


    def move(self):
        self.goto(self.xcor() + (MOVE_DISTANCE * self.direction_x), self.ycor() + (MOVE_DISTANCE * self.direction_y))


    def change_x(self):
        self.direction_x = -1


    def change_y(self):
        self.direction_y *= -1