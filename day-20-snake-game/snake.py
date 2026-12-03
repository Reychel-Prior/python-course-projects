from turtle import Turtle
class Snake:

    def __init__(self):
        self.initial_pos = [(0, 0), (-20, 0), (-40, 0)]
        self.segments = []
        self.initialize()


    def initialize(self):
        for position in self.initial_pos:
            new_segment = Turtle(shape="square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(position)
            self.segments.append(new_segment)
