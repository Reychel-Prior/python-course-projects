from turtle import Turtle

direction_x = 1
direction_y = 1
MOVE_DISTANCE = 10

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()


    def move(self):

        self.goto(self.xcor() + (MOVE_DISTANCE * direction_x), self.ycor() + (MOVE_DISTANCE * direction_y))