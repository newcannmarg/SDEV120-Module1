
# Olivia Shenefield Functions in Python
# this fuction takes variables x and y and determines which is greater.
def greater_than(x,y):
    if x > y:
        return True
    else:
        return False

# named variables
a = 10
b = 6

result = greater_than(a,b)

print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))

