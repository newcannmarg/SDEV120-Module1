

# Olivia Shenefield
# list of numbers to check
numbers = [3, 8, 15, 22, 27, 24, 41, 46, 53, 60, 67, 72, 79, 88, 95]



# program that determines whether a number is even or odd. the number variable holds one number from the list at a time.
for number in numbers:
    if number % 2 == 0:
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
