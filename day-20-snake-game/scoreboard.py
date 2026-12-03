from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.score = 0
        self.goto(0, 260)
        self.color("white")
        self.write_score()


    def write_score(self):
        self.clear()
        self.write(f"Score: {self.score}", False, align="center", font=('Arial', 20, 'normal'))

    def add_point(self):
        self.score += 1

    def update_score(self):
        self.add_point()
        self.write_score()
