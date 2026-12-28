"""
Exercise 3.12: Is it a power of the base?

Use recursion to check whether a number is a power of a given base. Assume the
base is a whole number greater than 1.
"""

def is_power_of(number, base):


  if number < base and number !=1:

    return bool(0)


  num1 = number / base
  if num1 == 1 or number == 1:
    return bool(1)
  return is_power_of(num1, base)


# Should be True
print("Run 1")
print(is_power_of(1,2), end= "\n\n")


# Should be True
print("Run 2")
print(is_power_of(64,4),end="\n\n")


# Should be False
print("Run 3")
print(is_power_of(70,10), end = "\n\n")
