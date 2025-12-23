#Choosing to create lines or dots. Combined approach forming random dots/lines

import random
import turtle

#challenge 1-How can we make dots?

turtle.speed(0)
turtle.width(20)
turtle.bgcolor("black")   # ← set background to black

paint = ['dark blue', 'blue', 'light blue', 'dark green', 'green', 'light green']

turtle.penup()            # prevents lines between points

for n in range(50):
    x = random.randint(-400, 400)
    y = random.randint(-400, 400)
    turtle.color(random.choice(paint))
    turtle.goto(x, y)
    turtle.pendown()
    turtle.forward(1)     # draws a small mark (optional)
    turtle.penup()

turtle.done()

#challenge 2-How can we make lines?
#turtle.forward(100)     # draws a small mark (optional, you can use 1 for dot 
