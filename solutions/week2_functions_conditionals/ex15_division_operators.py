"""
Exercise 2.15: Three kinds of division

Write a function that takes two numbers and an option: 1 for normal division,
2 for floor division, 3 for the remainder. Any other option is invalid.
"""

def testing_operators(x,y,c):
    if c <=0 or c > 3:
        print("Invalid option entered!")
        return
    if c==1:
        print("You have opted for arithmetic division!")
        ans = x/y
        return ans
    if c==2:
        print("You have opted for floor division!")
        ans = x//y
        return ans
    if c==3:
        print("You have opted for modulus!")
        ans = x%y
        return ans


print(testing_operators(15,4,1))
print(testing_operators(15,4,2))
print(testing_operators(15,4,3))

# An invalid option returns None
print(testing_operators(15,4,0))
