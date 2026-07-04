#Explain the term 'FUNCTION' in Python
#A funtion is a reuseable, self-contained block of code designed to perform a specific, isolated task.
#It can accept parameters (inputs), process them,and return the output.
#Functions help us avoid repeating code,amd make programs easier to read , test, and maintain.
#Funtions can be user-defined or built-in, and built-in ones can be imported to avoid bulky code and improve reuseability.
#Examples of function below:

def greet_user(name): #The function greets a user using the provided name.
    return f"Hi, {name} Welcome to Faculty of Computing" #This is the condition or the instruction given for every name inputted
print(greet_user("Juliette")) #This accepts the parament and print the instruction

#Explain string slicing with the syntax: [start:stop:step]
#String slicing is used to manipulate strings.
# - Start: The position where slicing begins(default is zero).
# - Stop: The position where the slicing ends(this index is not included).
# - Step:  Determines how many characters to move after each selection. A negative slices the string in reverse order.

#) Given:  s = "Python Programming" Write slices to obtain: - "Python", - "Programming", - Every second character,
# The string in reverse
str_value = "Python Programming"
print("First word:", str_value[0:6])
print("Second word:", str_value[7:19])
print("Every Second Character:", str_value[::2])
print("The String in Reverse:", str_value[::-1])

# Write a program segment of your choice to demonstrate the use of import math (math.pi)
import math
def circle_area(radius):
    return math.pi * radius ** 2
r = 5
print(f"Using a  radius of {r}:")
print(f"Area of a circle : {circle_area(r):2f}")
