# While Loop

# value = 1
# while value <= 10:
#     print("")
#     print(value)
#     if value == 5:
#         break
#     value += 1

# number = 1
# while number <= 10:
#     number += 1
#     if number == 5:
#         continue
#     print("")
#     print(number)
# else:
#     print("Number is now equal to " + str(number))

# For Loop

# names = ["Dave", "Sara", "John"]
# for x in names:
#     print("")
#     print(x)

# for x in "Mississippi":
#     print("")
#     print(x)

# for x in names:
#     if x == "Sara":
#         break
#     print("")
#     print(x)

# for x in names:
#     if x == "Sara":
#         continue
#     print("")
#     print(x)

# for x in range(4):
#     print("")
#     print(x)

# for x in range(2, 4):
#     print("")
#     print(x)

# for x in range(5, 101, 5):
#     print("")
#     print(x)
# else:
#     print("")
#     print("Glad that's over!")

names = ["Dave", "Sara", "John"]
actions = ["codes", "easts", "sleeps"]

# for name in names:
#     for action in actions:
#         print("")
#         print(name + " " + action + ".")

for action in actions:
    for name in names:
        print("")
        print(name + " " + action + ".")
