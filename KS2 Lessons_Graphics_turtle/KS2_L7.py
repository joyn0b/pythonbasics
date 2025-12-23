import turtle
import random

#Creates a spiral using random colors
#this task explains how to return to starting point 0,0.
#We're not going anywhere to move x,y.
#think of seth as a compass. 0 → right (east),90 → up (north),180 → left (west), 270 → down (south)

#challenge 1
turtle.speed(0)
turtle.width(6)

paint = ['blue', 'green', 'yellow','red']


for n in range(100):
    turtle.goto(0,0)
    angle=random.randint(0,360)
    length=random.randint(150,250)
    turtle.color(random.choice(paint))
    turtle.seth(angle)
    turtle.forward(length)


#challenge 2 is to use RGB values

#turtle.speed(0)
#turtle.width(6)

#turtle.colormode(255)

#paint = [(40, 47, 68), (186, 44, 115), (178, 201, 171)]


#for n in range(100):
  #turtle.goto(0,0)
  #angle=random.randint(0,360)
  #length=random.randint(150,250)
   #turtle.color(random.choice(paint))
   #turtle.seth(angle)
   #turtle.forward(length)
