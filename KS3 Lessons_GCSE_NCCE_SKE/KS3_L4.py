#Section 2 Python Concepts
#if else if, else statements using  or operator


yourAge = int(input("How old are you?: "))
if yourAge <=6:
    print ("Perfect I want to find books children like:")
    your_book_choice=input("What's your favourite picture book?: ")
    print("Good choice, I love", your_book_choice, "too!")

#this works too: elif 7 <= yourAge <= 10
elif yourAge > 6 and yourAge <= 10:
  print ("Perfect I want to find books children like:")
  your_book_choice=input("What's your favourite story book?: ")
  print("Good choice, I love", your_book_choice, "too!")
elif yourAge >11 and yourAge <= 16:
  print ("Perfect I want to find books children like:")
  your_book_choice=input("What's your favourite novel?: ")
  print("Good choice, I love", your_book_choice, "too!")   
else:
    print("thanks for helping, but only children 16 or under can answer")


