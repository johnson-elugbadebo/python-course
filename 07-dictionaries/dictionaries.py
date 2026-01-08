# Dictionaries

band1 = {"vocals": "Plant", "guitar": "Page"}
band2 = dict(vocals="Plant", guitar="Page")

print("")
print(band1)
print("")
print(band2)
print("")
print(type(band1))
print("")
print(len(band1))

# Access Items in Dictionary
print("")
print(band1["vocals"])
print("")
print(band1.get("guitar"))

# List all Keys
print("")
print(band1.keys())
print("")
print(band1.values())

# List all Keys / Values at Tuples
print("")
print(band1.items())

# Verify if key exists
print("")
print("guitar" in band1)
print("")
print("triangle" in band1)

# Change values
print("")
band1["vocals"] = "Coverdale"
band1.update({"bass": "JPJ"})
print(band1)

# Remove items
print("")
print(band1.pop("bass"))
print(band1)

print("")
band1["drums"] = "Bonham"
print(band1)

print("")
print(band1.popitem())  # returns a tuple
print(band1)

# Delete items
print("")
band1["drums"] = "Bonham"
del band1["drums"]
print(band1)

print("")
band2.clear()
print(band2)

# del band2

# Copy Dictionaries - Wrong Way
# print("")
# band3 = band1  # creates a reference, not a copy
# print("Bad Copy!")
# print(band3)
# print(band1)

# print("")
# band3["drums"] = "Dave"
# print(band1)

# Copy Dictionaries - Right Way
print("")
band3 = band1.copy()  # creates a copy
band3["drums"] = "Dave"
print("Good Copy!")
print("")
print(band1)
print("")
print(band3)

# Copy Dictionaries - Right Way - Consructor Function
print("")
band3 = dict(band1)  # creates a copy
print("Good Copy!")
print("")
print(band3)

# Nested Dictionary
print("")
member1 = {"name": "Plant", "instrument": "vocals"}
member2 = {"name": "Page", "instrument": "guitar"}
band4 = {
    "member1": member1,
    "member2": member2,
}
print(band4)
print("")
print(band4["member1"]["name"])

# Sets
print("")
nums1 = {1, 2, 3, 4}
nums2 = set((1, 2, 3, 4))
print(nums1)
print(nums2)
print(type(nums2))
print(len(nums2))

# Sets - No Duplicates Allowed
nums3 = {1, 2, 2, 4}
print("")
print(nums3)

# True is a dupe of 1, False is a dupe of 0
print("")
nums4 = set((1, True, 2, False, 3, 4, 0))
print(nums4)

# Check if value is in set
# Can't refer to an element in the set with an index position or key
print("")
print(2 in nums2)

# Add Element to Set
print("")
nums2.add(8)
print(nums2)

# Add elements from one Set to Another
print("")
nums5 = set((5, 6, 7))
nums2.update(nums5)
print(nums2)

# You can use update with lists, tuples, dictionaries, and sets

# Merge 2 sets to create new set
print("")
set1 = set((1, 2, 3))
set2 = set((5, 6, 7))
newset1 = set1.union(set2)
print(newset1)

# Keep only the duplicates in 2 different sets
print("")
set3 = set((1, 2, 3))
set4 = set((2, 3, 4))
set3.intersection_update(set4)
print(set3)

# Keep everything except the duplicates
print("")
set5 = set((1, 2, 3))
set6 = set((2, 3, 4))
set5.symmetric_difference_update(set6)
print(set5)
