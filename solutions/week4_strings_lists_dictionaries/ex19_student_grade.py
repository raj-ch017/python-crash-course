"""
Exercise 4.19: Exam results

Print a student's name and exam result, with the names lined up on the right.
"""

def student_grade(name,grade):
    result = "{x:>5} received {y}% on the exam".format(x=name,y=grade)
    return result

print(student_grade("Reed",80))
print(student_grade("Paige",95))
