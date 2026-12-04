from turtle import Turtle

WIDTH = 100
LENGTH = 20
MOVE_DISTANCE = 20

class Paddle(Turtle):

    def __init__(self, x_cor, y_cor):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.setheading(90)
        self.shapesize(stretch_wid=WIDTH, stretch_len=LENGTH)
        self.goto(x_cor, y_cor)


    def up(self):
        self.forward(MOVE_DISTANCE)


    def down(self):
        self.backward(MOVE_DISTANCE)