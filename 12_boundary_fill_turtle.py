# Aim: To demonstrate boundary filling by coloring a closed region using Turtle.

import turtle

screen = turtle.Screen()
screen.title("Boundary Fill Demonstration")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(5)
t.pensize(3)

# Draw and fill a closed polygon, keeping the outline as its boundary.
vertices = [(-120, -80), (0, 120), (120, -80), (-120, -80)]

t.penup()
t.goto(vertices[0])
t.pendown()
t.fillcolor("red")
t.begin_fill()

for point in vertices[1:]:
    t.goto(point)

t.end_fill()
t.hideturtle()
turtle.done()
