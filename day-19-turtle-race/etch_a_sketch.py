from turtle import Turtle, Screen

tilin = Turtle()
screen = Screen()

def move_forwards():
    tilin.forward(10)

def turn_right():
    tilin.right(5)

def turn_left():
    tilin.left(5)

def move_backwards():
    tilin.backward(10)

screen.listen()
screen.onkey(fun=move_forwards, key="w")
screen.onkey(fun=turn_right, key="d")
screen.onkey(fun=turn_left, key="a")
screen.onkey(fun=move_backwards, key="s")
screen.exitonclick()
