#Leap year checker using operators and mod


# Ask the user for their year of birth
year_of_birth = int(input("Please enter the year of your birth: "))

# Check if the year is a leap year
if (year_of_birth % 4 == 0 and year_of_birth % 100 != 0) or (year_of_birth % 400 == 0):
    print(year_of_birth, "is a leap year.")
else:
    print(year_of_birth, "is not a leap year.")
