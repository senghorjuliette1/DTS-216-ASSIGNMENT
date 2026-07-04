#Generate a code using this if-elif-else conditional1 statement that classify student's scores into grades
def generate(grade):
    if grade >= 70:
        return "A"
    elif grade >= 60:
        return "B"
    elif grade >= 50:
        return "C"
    elif grade >= 45:
        return "D"
    elif grade >= 40:
        return "E"
    else:
        return "F"
#Generate the function that hold the scores for five courses; calculate the average and grades it
def generate_report(scores): #This line code holds the courses scores
    average = sum(scores) / len(scores) #This calculate the average of scores
    avg_grade = generate(average)

    print(f"Individual Scores:n {scores}") #This is the code that generates the output of the individual score
    print(f"Average Score: {average}") #This is the code that generates the output of the Average score
    print(f"Grade: {avg_grade}") #This is the code tha generates the output for the Average Grade
    return average, avg_grade

course_scores = [90,70,88,60,22] 
generate_report(course_scores)
#QUESTION 1B: DEMONSTRATE THE USE OF LISTS, DICTIONARIES, AND SETS WITH EXAMPLES
#Showing with example, the use of List
my_List = ["Musa", "James", "Precious", "Peter"]
my_List.append("John")
print("Output for List", my_List)

#Showing with example, the use of Tuple
my_Tuple = ("Cake", "Clothes", "Ladder")
print("Output for Tuple:", my_Tuple) 

#Showing with example, the use of Dictionaries
my_Dict = {
    "Name": "Senghor Juliette Oluwatobi",
    "Course": "DTS 216",
    "Matric No.": "DSA/2024/1128"
}
print("Output for Dictionary:", my_Dict)
print("Assesing a specific data:", my_Dict["Course"])

#Showing with example, the use of set
set_int = {80,20,50,33,40,65}
print("Set:", set_int)


#QUESTION 1C: SHOW TYPE COHNVERSION BETWEEN INT, FLOAT AND STRING
string_val = "60"
int_val = int(string_val)
float_val = float(int_val)
str_val = str(float_val)

print("Output for String to Int:", int_val, "Checking output type:", type(int_val))
print("Output for Int to Float:", float_val, "Checking output type:", type(float_val))
print("Output for Float back to String:", str_val, "Checking output type:", type(str_val))

#QUESTION 1D: IMPLEMENT A PROGRAM THAT USES LOOPS AND LOOP CONTROL STATEMENTS
for number in range(1, 100):
    is_prime = True

    for i in range(2, number):
        if number % i == 0: #This checks the number and divide each number by i(which means divides by 2 to 100) and if it has a remainder then it is a prime number, else it is not
            is_prime = False
            break

    if is_prime:
         print(number)