from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.score = 0
        self.goto(0, 260)
        self.color("black")
        self.write_score()


    def write_score(self):
        self.clear()
        self.write(f"Score: {self.score}", False, align="right", font=FONT)

    def add_point(self):
        self.score += 1
        self.write_score()