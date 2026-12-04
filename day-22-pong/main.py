from turtle import Turtle, Screen
from paddle import Paddle

screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=800, height=600)

paddle = Paddle(350, 0)

screen.listen()
screen.onkey(paddle.up(), "Up")
screen.onkey(paddle.down(), "Down")

screen.exitonclick()