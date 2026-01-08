import math

# String data type
# Literal assignment
first = "Dave"
last = "Gray"

# print(type(first))
# print(type(first) is str)
# print(isinstance(first, str))

# Constructor Function
# pizza = str("Pepperoni")
# print(type(pizza))
# print(type(pizza) is str)
# print(isinstance(pizza, str))

# Concatenation
# fullname = first + " " + last
# print(fullname)

# Casting a number to a string
# decade = str(1980)
# print(type(decade))
# print(decade)

# Multiple lines
multiline = """
Hey, how are you?

I was just checking in

All good?
"""
# print(multiline)

# Escaping special characters
# sentence = "I'm back at work!\tHey!\n\nWhere's this at\\located?"
# print(sentence)

# String Methods
# print(first)
# print(first.lower())
# print(first.upper())
# print(first)

# print(multiline.title())
# print(multiline.replace("good", "ok"))
# print(multiline)

print(len(multiline))
multiline += "                                    "
multiline = "                                    " + multiline
print(len(multiline))

print(len(multiline.strip()))
print(len(multiline.lstrip()))
print(len(multiline.rstrip()))

print("")

# Bulid a menu
title = "menu".upper()
print(title.center(20, "="))
print("Coffee".ljust(16, ".") + "$1".rjust(4))
print("Muffin".ljust(16, ".") + "$2".rjust(4))
print("CheeseCake".ljust(16, ".") + "$4".rjust(4))

print("")

# String index values
print(first[0])
print(first[-1])
print(first[1:])

print("")

# Some methods return Booleans
print(first.startswith("D"))
print(first.endswith("Z"))

print("")

# Booleans
myvalue = True
x = bool(False)

print(type(x))

print("")

# Numeric data types

# Intergers
price = 100
best_price = int(80)
print(type(price))
print(isinstance(best_price, int))

print("")

# Floats
gpa = 3.28
y = float(1.14)
print(type(gpa))

print("")

# Complex type
comp_value = 5 + 3j
print(type(comp_value))
print((comp_value.real))
print((comp_value.imag))

print("")

# Built in Functions for Numbers
print(abs(gpa))
print(abs(gpa * -1))
print(round(gpa))
print(round(gpa, 1))

print("")

print(math.pi)
print(math.sqrt(64))
print(math.ceil(gpa))
print(math.floor(gpa))

# Cast a String to a Number
print("")

zipcode = "02138"
zip_value = int(zipcode)
print(type(zip_value))
