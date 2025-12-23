#while loops, forever loops section 4

# Set total to 0
total = 0

# Output initial instruction to the user
print("Enter a number (enter 0 to stop): ")

# Input the first number
num = int(input())

# While loop will continue until 'num' is not equal to 0
while num != 0:
    # Add the current number to 'total'
    total += num
    # Display the instruction again and input the next number
    print("Enter a number (enter 0 to stop): ")
    num = int(input())

# Once the loop ends (when 'num' is equal to 0), output the total of the numbers
print("The total of the numbers is:", total)
