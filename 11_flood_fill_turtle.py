# Aim: To demonstrate the flood-fill style area-filling operation using Turtle.

import turtle

screen = turtle.Screen()
screen.title("Flood Fill Demonstration")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(5)
t.pensize(3)

# Draw a closed square boundary.
t.penup()
t.goto(-100, -100)
t.pendown()
for _ in range(4):
    t.forward(200)
    t.left(90)

# Fill the enclosed area.
t.penup()
t.goto(-100, -100)
t.setheading(0)
t.pendown()
t.fillcolor("red")
t.begin_fill()
for _ in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()

t.hideturtle()
turtle.done()
