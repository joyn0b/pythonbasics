#creating a gradient. As X moves from left to right it changes color

#import turtle
#turtle.speed(0)
#turtle.colormode(255)

#for x in range (0,200):
   # turtle.color(255,128,x)
   # turtle.goto(x,0)
   # turtle.goto(x,200)
    
#challenge 2-How can we make a gradient on a spiral circle?

import turtle
turtle.colormode(255)
turtle.speed(0)
turtle.width(3)


for a in range (0,180):
    turtle.goto(0,0)
    turtle.color(255,a,0)
    turtle.rt(2)
    turtle.fd(300)
  
   
