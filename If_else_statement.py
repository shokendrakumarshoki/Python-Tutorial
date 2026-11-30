#if and else statement
age = int(input("Enter your age: "))
if age >= 18:
    print("you can apply for Driving Licence")

else:
    print("you are not eligible for driving licence")


#elif statement
marks = int(input("Enter your marks: "))
if marks >= 80:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 40:
    grade = "C"
elif marks < 40:
    grade ="Fail"
    
print ("your grade is: ", grade)