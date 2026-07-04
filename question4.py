#What is the purpose of type() function? Show it is not output for: type(10), rtype(0,5), type(True), type("hello")
print("Checking type(10):", type(10) )
print("Checking type(10,5):", type(10.5))
print("Checking type(True):", type(True))
print("Checking type('hello'):", type("hello"))

#Explain operator precedeence in Python, Evaluate the expression: 3 + 4 *2 **2 -1
calc = 3 + 4 * 2 ** 2 -1 
print(calc) #It followed the following order: Raised to the power, Multiplication, Addition, & Subtraction
#In the equation 3 + 4 * 2 **2 - 1
#2 ** 2 = 4 (Two raised to the power of 2 gives 4)
# 4 * 4 = 16 (4 from the equation, multiplied by 4 gotten from 2 ** 2, gives 16)
# 3 + 16 = 19 (3 from the equation added to 16 which is from 19 , above)
# 19 - 1 = 18 (19 which is from the above equation - 1 is equal to 18)

#What is the difference between break and continuue statements? Write program segment:
#For a loop that prints number from 1 to 10 but skips 2 using continue
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
print()

#And also for a loop that stops at 5 using break
for i in range(1, 100):
    if i == 5:
        break #From the output, this checks if in range 1 to 10, there exists 5, it stops generating to 10 once it gets to 5
    print(i)
print()
