"""
Exercise 4.12: Order of arrival

Drew listed the first students to arrive, in order. Jamie listed the ones who
came later, but in reverse. Combine both lists into the order in which everyone
arrived.
"""

def combine_lists(list1,list2):
    """
    Parameters:
        list1 (list): A list of strings containing the name of students in
                      the reverse order that Jamie noted
        list2 (list): A list of strings containing the name of students that
                      Drew noted, in the order they arrived in the classroom

    Return:
        final_list (list): A list of strings containing the names of students
                            in the order they arrived in the classroom.
    """

    first_list = list2
    second_list = []
    length_list1 = len(list1)
    count = -1

    for index in range(length_list1):

        student_name = list1[count]
        second_list.append(student_name)
        count -= 1
        if abs(count) > length_list1:
            break

    final_list = first_list + second_list
    return (final_list)


Jamies_list = ["Alice", "Cindy", "Bobby", "Jan", "Peter"]
Drews_list = ["Mike", "Carol", "Greg", "Marcia"]

print("Jamies' List: {}".format(Jamies_list))
print("Drews' List: {}".format(Drews_list),end="\n\n\n")

print("Run 1")
print("Expected Output: ['Mike', 'Carol', 'Greg', 'Marcia', 'Peter', 'Jan', 'Bobby', 'Cindy', 'Alice']")
print("Output Returned: {}".format(combine_lists(Jamies_list, Drews_list)))
