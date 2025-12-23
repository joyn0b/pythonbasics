#Making the game fizzBuzz

#challenge 1- simple, long way

#for i in range(1, 101):
 #   if i % 3 == 0 and i % 5 == 0:
  #      print("Fizz Buzz")
   # elif i % 3 == 0:
    #    print("Fizz")
    #elif i % 5 == 0:
     #   print("Buzz")
    #else:
#        print(i)

#Challenge 2: using else if anf list make the game fizzBuzz


i = 1
while i <= 100:
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
    i += 1
