users = ["Dave", "John", "Sara"]
data = ["Dave", 42, True]
emptylist = []

# ADD REMOVE ITEMS FROM LIST

print("")
print("Dave" in emptylist)
print("")
print(users[0])
print("")
print(users[-1])
print("")
print(users.index("Sara"))
print("")
print(users[0:2])
print("")
print(users[1:])
print("")
print(users[-3:-1])
print("")
print(len(data))
print("")
users.append("Elsa")
print(users)
print("")
users += ["Jason"]
print(users)
print("")
users.extend(["Robert", "Jimmy"])
print(users)
print("")
# users.extend(data)
# print(users)
users.insert(0, "Bob")
print(users)
print("")
users[2:2] = ["Eddie", "Alex"]
print(users)
print("")
users[1:3] = ["Robert", "JPJ"]
print(users)
print("")
users.remove("Bob")
print(users)
print("")
print(users.pop())
print("")
print(users)
print("")
del users[0]
print(users)
print("")
# del data
data.clear()
print(data)

# SORT LISTS
users[1:2] = ["dave"]
print("")
users.sort()
print(users)
print("")
users.sort(key=str.lower)
print(users)
print("")

nums = [4, 42, 78, 1, 5]
nums.reverse()
print(nums)
print("")
# nums.sort(reverse=True)  # descending, mutates lists
print(nums)
print("")
# nums.sort(reverse=False)  # ascending, mutates lists
print(nums)
print("")

# Sort lists using global sorted method, Non-mutating
print(sorted(nums, reverse=True))
print("")
print(nums)

# 3 ways to make copy of list
numscopy = nums.copy()
mynums = list(nums)
mycopy = nums[:]
print("")
print(numscopy)
print(mynums)
mycopy.sort()
print(mycopy)
print(nums)

print("")
print(type(nums))
print("")
mylist = list([1, "Neil", True])
print(mylist)

# Tuples, data and order of data in tuples does not change

mytuple = tuple(("Dave", 42, True))
anothertuple = (1, 4, 2, 8, 2, 2)  # packing the tuple
print("")
print(mytuple)
print(type(mytuple))
print(type(anothertuple))

# Copy Tuple
print("")
newlist = list(mytuple)
newlist.append("Neil")
newtuple = tuple(newlist)
print(newtuple)

# Unpack Tuple
print("")
(one, *two, hey) = anothertuple
print(one)
print(two)
print(hey)

print("")
print(anothertuple.count(2))
