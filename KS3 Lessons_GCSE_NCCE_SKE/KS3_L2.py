#Creating a program to ask for age, name and favourite colour
#Solution:
#All variables are empty to start with
name = ""
age = 0
colour = ""

#Welcome message and instruction
print("Welcome to Pythonbot")
print("I am going to ask you a few questions.")

#Questions
name = input("Please enter your name: ")
age = int(input("Please enter your age: "))
colour = input("Please enter your favourite colour: ")

#Output statements
#HERE THE COMMA separates the data type so string then in (age+7)
print("Hello", name)
print("Just think in 7 years you will be", age +  7)
print("I love the colour ", colour)
