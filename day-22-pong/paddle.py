from turtle import Turtle

WIDTH = 20
LENGTH = 100

class Paddle(Turtle):

    def __init__(self, x_cor, y_cor):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=WIDTH, stretch_len=LENGTH)
        self.goto(x_cor, y_cor)
