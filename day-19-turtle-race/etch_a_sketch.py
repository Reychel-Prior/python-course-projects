from turtle import Turtle, Screen

tilin = Turtle()
screen = Screen()

def move_forwards():
    tilin.forward(10)

screen.listen()
screen.onkey(fun=move_forwards, key="space")
screen.exitonclick()
