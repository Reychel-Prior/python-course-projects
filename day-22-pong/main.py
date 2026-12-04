from turtle import Turtle, Screen
from paddle import Paddle
import time

screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=800, height=600)
screen.tracer(0) # turn off any auto screen update

paddle = Paddle(350, 0)

screen.listen()
screen.onkey(paddle.up(), "Up")
screen.onkey(paddle.down(), "Down")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

screen.exitonclick()