from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.score = 0
        self.goto(0, 260)
        self.update_score()


    def update_score(self):
        self.write("Score: ", False, align="center")
