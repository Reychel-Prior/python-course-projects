from turtle import Turtle

direction_x = 1
direction_y = 1

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()


    def move(self):

        self.goto(self.xcor() + (20 * direction_x), self.ycor() + (20 * direction_y))