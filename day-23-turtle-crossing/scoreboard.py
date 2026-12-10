from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.level = 0
        self.goto(0, 260)
        self.color("black")
        self.write_score()


    def write_score(self):
        self.clear()
        self.write(f"Level: {self.level}", False, align="right", font=FONT)

    def level_up(self):
        self.level += 1
        self.write_score()