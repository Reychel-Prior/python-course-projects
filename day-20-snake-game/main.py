from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")

initial_coords = [0, -20, -40]
snake = []

for i in range(3):
    new_square = Turtle(shape="square")
    new_square.color("white")
    new_square.penup()
    new_square.goto(x=initial_coords[i], y=0)
    snake.append(new_square)




screen.exitonclick()