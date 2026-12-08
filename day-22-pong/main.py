from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time

COORDS_1 = (350, 0)
COORDS_2 = (-350, 0)

screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=800, height=600)
screen.tracer(0) # turn off any auto screen update

paddle_1 = Paddle(COORDS_1)
paddle_2 = Paddle(COORDS_2)
ball = Ball()

screen.listen()
screen.onkey(paddle_1.up, "Up")
screen.onkey(paddle_1.down, "Down")

screen.onkey(paddle_2.up, "w")
screen.onkey(paddle_2.down, "s")

game_is_on = True
while game_is_on:
    screen.update()
    ball.move()
    time.sleep(0.05)

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

screen.exitonclick()