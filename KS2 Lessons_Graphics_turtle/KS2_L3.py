#Creating circles using coordinates at random

import turtle
import random

#Challenge 1-How to mark random coordinate points using an x,y graph

#Note: because turtle is a shared object anyone that uses that object
#has the below configurations/same state.speed and pu will apply because turtle is a shared object as mentioned above


turtle.speed (0)
turtle.pu()
paint=['red','blue','yellow','green']


#within the for loop it will repeat 50 times
for n in range(50):
    x=random.randint(-400,400)
    y=random.randint(-400,400)
    size=random.randint(80,400)
    turtle.color(random.choice(paint))
    turtle.goto(x,y)
    turtle.dot(size)
    
#Challenge 2-Explain why we have code outside the for loop. What is this doing?
    #because turtle is a shared object anyone that uses that object

#Challenge 3-How can we use different shades of color? 'dark gren','light green', etc.
