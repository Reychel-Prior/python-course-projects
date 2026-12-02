from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")

initial_pos = [(0, 0), (-20, 0), (-40, 0)]
snake = []

for position in initial_pos:
    new_square = Turtle(shape="square")
    new_square.color("white")
    new_square.penup()
    new_square.goto(position)
    snake.append(new_square)




screen.exitonclick()