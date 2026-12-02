#Q1. Take a score as input and print the grade based on the following:
#1.	90+ : “A”
#2.	80–89 : “B”
#3.	70–79 : “C”
#4.	60–69 : “D”
#5.	Below 60 : “F”
#6.	Use a basic if / else statement to determine the grade.

score = int(input("Score: "))
if score >= 90:
    grade = "A"
elif 80 <= score <= 89:
    grade = "B"
elif 70 <= score <= 79:
    grade = "C"
elif 60 <= score <= 69:
    grade = "D"
else:
    grade ="F"
    
print ("your grade is: ", grade)


#Q2. Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
#7.	Add a new student and grade.
#8.	Update an existing student's grade.
#9.	Print all student grades.
#10.	Use a dictionary and basic operations with if / else.

#Create a dictionary where the keys are student names and the values are their grades
grade = {
    "Ram": "A+",
    "Lakshman": "A",
    "Bharat": "B",
    "Shatrughan": "C+",
    "Hanuman": "C"
}
grade["Sugriv"] = "D" #Add a new student and grade
print(grade) #print all student grades

#8.	Update an existing student's grade.
student = ["Ram", "Lakshman", "Bharat", "Shatrughan", "Hanuman", "Sugriv"]
new_grade = ["A++", "A+", "B+", "B", "C+", "D+"]

for i in student:
    if i in grade:
        grade[i] = new_grade[student.index(i)]
    else:
        print(f"{i} is not in the grade dictionary")
print(grade) 


#3. Write to a File
#1.	Write a program to create a text file and write some content to it, 
# using file functions like open() and write().

with open("example.txt", "w") as file:
    file.write("Hello, world!\n")
    file.write("This is a new text file created in Python.")

print("File created successfully.")



#4. Read from a File
#Open the file in read mode and use file.read() to read and display its content.
# read the content of the file 
file = open("example.txt", "r") 
data = file.read()
print(data)
file.close()

