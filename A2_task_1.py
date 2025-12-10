#Program to check if a number is odd or even

# Get input from user
number = int(input("Enter a number: "))

# Check if the number is odd or even
if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")