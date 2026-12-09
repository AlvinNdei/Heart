import turtle#module that draws graphics and animations
import math#a math module

#Screen setup for drawing
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("A Heart for you")

#turtle setup
t = turtle.Turtle()

t.speed(0)
t.hideturtle()
t.color("#ffb6c1")
t.pensize(1)
t.penup()

for scale in range(11,17):
    for i in range(120):
        angle = i * (math.pi *2 )/120

        x=16 * (math.sin(angle) ** 3) * scale
        y=(13 * math.cos(angle) - 5 * math.cos(2 * angle)- 2 * math.cos(3 * angle) - math.cos(4 * angle)) * scale
        if i ==0:
            t.goto(x,y)
            t.pendown()
        else:
            t.goto(x,y)

        t.goto(0,120)

t.penup()
t.goto(0,-10)
t.color("white")
t.write("I LOVE YOU", align="center", font=("Arial", 16, "bold"))

turtle.done()