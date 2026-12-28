"""
Exercise 2.12: Greet by name

Return "Welcome back Taylor!" when the name is Taylor, and "Hello there, "
followed by the name for everyone else.
"""

def greeting(name):

  if name == "Taylor":
    return "Welcome back Taylor!"

  else:
    return "Hello there, " + name

print(greeting("Taylor"))
print(greeting("John"))
