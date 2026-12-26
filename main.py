from Student import *

name = input("Enter student name: ")
grades = list(map(float, input("Enter student grades: ").split()))

if grades:
    avg = avg_grade(grades)

    print("student:", name)
    print("Avg =", avg)
    print("max = %g" % max_grade(grades))
    print("status =", student_status(avg))
else:
    print("No grades entered.")