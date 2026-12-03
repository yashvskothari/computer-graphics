# Aim: To create a simple picture using Python Turtle graphics functions.

import turtle

screen = turtle.Screen()
screen.title("Picture Using Turtle")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)
t.pensize(3)

# Draw a square-like outer shape.
for _ in range(4):
    t.forward(100)
    t.left(90)

# Draw a triangle inside the picture.
t.penup()
t.goto(0, 100)
t.pendown()
for _ in range(3):
    t.forward(100)
    t.left(120)

# Draw a circle.
t.penup()
t.goto(50, -40)
t.pendown()
t.circle(25)

t.hideturtle()
turtle.done()
