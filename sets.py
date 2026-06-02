# In sets elements are not repeated
# we cannot access elements in sets by indexing

set = {1, 5, 32, 54, 3, 3, 5, 25, "millie booby brown"}

print(set, type(set))

set.add(100)
print(set)

set.remove(1)
print(set)

# sets union and intersection

s1 = {1, 2, 3, 55, 3, 400, 100}
s2 = {33, 44, 55, 66, 100, 200}

print(s1.union(s2))
print(s1.intersection(s2))

