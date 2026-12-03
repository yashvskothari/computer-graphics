# Aim: To demonstrate basic graphics functions using Python Turtle.

import turtle

screen = turtle.Screen()
screen.title("Turtle Graphics Functions")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(4)
t.pensize(3)

# Draw a line.
t.penup()
t.goto(-180, 100)
t.pendown()
t.forward(120)

# Draw a circle.
t.penup()
t.goto(-100, 20)
t.pendown()
t.circle(50)

# Draw a square.
t.penup()
t.goto(40, 80)
t.pendown()
for _ in range(4):
    t.forward(100)
    t.right(90)

# Draw a red dot.
t.penup()
t.goto(150, -100)
t.dot(18, "red")

t.hideturtle()
turtle.done()
