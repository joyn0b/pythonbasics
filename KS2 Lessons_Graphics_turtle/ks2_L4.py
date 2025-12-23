#Creating lines using randomcolors, on a black background and using pen up or down

import random
import turtle


#Challenge 1-How can we make random lines of different colour?

turtle.speed(0)
turtle.width(20)

paint=['dark blue', 'blue', 'light blue', 'dark green', 'green', 'light green']

turtle.bgcolor("black")

for n in range (50):
    x=random.randint(-400,400)
    y=random.randint(-400,400)
    turtle.color(random.choice(paint))
    turtle.goto(x,y)
  


#Challenge 2- How can we disconnect our lines using pu(penup) or pd(pendown)?

#turtle.speed(0)
#turtle.width(20)
#turtle.pu()
#paint=['dark blue', 'blue', 'light blue', 'dark green', 'green', 'light green']
#turtle.bgcolor("black")

#for n in range (50):
   # x=random.randint(-400,400)
    #y=random.randint(-400,400)
   #turtle.pendown()
    #turtle.color(random.choice(paint))
    #turtle.goto(x,y)
    #turtle.penup() ##with this line and line below you can create spacing between lines
   # turtle.forward(50)
