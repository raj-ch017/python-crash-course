"""
Exercise 2.9: Exam grade

Turn a score out of 100 into a grade: above 95 is "Top Score", 60 to 95 is
"Pass", and anything lower is "Fail".
"""

def exam_grade(score):
    """
    Determines the exam grade based on the
    provided score

    Parameters:
        score (float): The score obtained in the exam

    Returns:
        str: A string indicating the grade
    """

    if score > 95:
        grade = "Top Score"

    elif score >= 60 and score <= 95:
        grade = "Pass"

    else:
        grade = "Fail"

    return grade


# Should be Pass
print("Run 1")
print("Score of 65:",exam_grade(65),end="\n\n")

# Should be Fail
print("Run 2")
print("Score of 55:",exam_grade(55),end="\n\n")

# Should be Pass
print("Run 3")
print("Score of 60:",exam_grade(60),end="\n\n")

# Should be Pass
print("Run 4")
print("Score of 95:",exam_grade(95),end="\n\n")

# Should be Top Score
print("Run 5")
print("Score of 100:",exam_grade(100),end="\n\n")

# Should be Fail
print("Run 6")
print("Score of 0:", exam_grade(0),end="\n\n")
