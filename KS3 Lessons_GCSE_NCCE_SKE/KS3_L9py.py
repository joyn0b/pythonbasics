#Nested if statements using logical operators.

#Challenge 1: Decide is it the weekend and is it sunny?
weekend=input("Is it the weekend?")
if weekend == "yes":
  sunny = input("Is it sunny?")
  if sunny == "yes":
    print("We should go to the beach")
  else:
    print("We should go to the cinema")
else:
  print("We should go to work")
print("Have a nice day!")
