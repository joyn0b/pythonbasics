#this lesson is on mixing colours
#The number 255 in RGB usually refers to the maximum intensity for one of the primary colors
#(Red, Green, Blue), like 1.0 is. Both are 'colormodes'
#turtle.color(0.2, 0.7, 0.8)#this is decimal version of rgb colors.
#so 1.0 is a full color like black 255), 

#challenge 1-how can we use decimals to show colours?
import turtle

turtle.colormode(1.0)
turtle.bgcolor(0.0, 0.0, 0.0)   # black background
turtle.color(1.0, 1.0, 1.0)     # white pen

turtle.dot(500)

turtle.done()


#challenge 2- how can we use the standard rgb to set colours

#import turtle
#turtle.colormode(255)
#turtle.bgcolor(0,0,0)
#turtle.color(255,255,255)
#turtle.dot(500)

#turtle.done() ##tells python I’ve finished drawing — keep the window open.
