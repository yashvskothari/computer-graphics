import turtle
def draw_flower():
  turtle.color("black")
  turtle.bgcolor("white")
  turtle.width(2)
for i in range(8):
  turtle.penup()
  turtle.goto(0,0)
  turtle.setheading(i*45)
  turtle.pendown()
  turtle.circle(100,60)
  
def main():
  draw_flower()
  turtle.hideturtle()
  turtle.done()
  
main()