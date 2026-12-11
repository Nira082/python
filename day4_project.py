#Create a mimi project for student result checker
name = input("Enter student name:")
marks = float(input("Enter marks:"))
if marks >= 80:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 40:
    grade = "C"
else:
    grade = "Needs improvement"
print("Student:", name)
print("Your grade is", grade)    