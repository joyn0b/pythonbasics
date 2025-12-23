#Logical operators

#Predict first then investigate the following statements
a = 1
b = 2
c = 3
d = -1

#Q1
if a >0 and c >0:
  print("Both numbers bigger than zero")

#Q2
if a<0 or d<0:
  print("We have found a negative number")

#Q3
if c < 1 and a < 1:
  print("Numbers are less than 1")

#Q4
if not c == b:
  print("c is not the same as b.")


#challenge 2-compare operators
  #Checking inputs
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
if number1 > number2:
  print(number1, "is the largest number.")
elif number2 > number1:
  print(number2, "is the largest number.")
else:
  print("The numbers match.")
