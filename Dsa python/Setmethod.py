# ==============================
# Python Set Methods Example
# ==============================

# Creating two sets
setA = {1, 2, 3, 4}
setB = {3, 4, 5, 6}

print("Set A:", setA)
print("Set B:", setB)

# --------------------------------------------------
# add()
# Description: Adds a single element to the set.
# --------------------------------------------------
setA.add(7)
print("\nAfter add(7):", setA)

# --------------------------------------------------
# update()
# Description: Adds multiple elements to the set.
# --------------------------------------------------
setA.update([8, 9])
print("After update([8, 9]):", setA)

# --------------------------------------------------
# remove()
# Description: Removes the specified element.
# Raises KeyError if the element is not found.
# --------------------------------------------------
setA.remove(9)
print("After remove(9):", setA)

# --------------------------------------------------
# discard()
# Description: Removes the specified element.
# Does NOT raise an error if the element is absent.
# --------------------------------------------------
setA.discard(10)
print("After discard(10):", setA)

# --------------------------------------------------
# pop()
# Description: Removes and returns a random element
# from the set.
# --------------------------------------------------
removed = setA.pop()
print("Removed using pop():", removed)
print("After pop():", setA)

# --------------------------------------------------
# copy()
# Description: Creates and returns a copy of the set.
# --------------------------------------------------
copySet = setA.copy()
print("Copied Set:", copySet)

# --------------------------------------------------
# union()
# Description: Returns a new set containing all
# unique elements from both sets.
# --------------------------------------------------
print("Union:", setA.union(setB))

# --------------------------------------------------
# intersection()
# Description: Returns a new set containing only
# the common elements of both sets.
# --------------------------------------------------
print("Intersection:", setA.intersection(setB))

# --------------------------------------------------
# difference()
# Description: Returns elements that are in setA
# but not in setB.
# --------------------------------------------------
print("Difference (A-B):", setA.difference(setB))

# --------------------------------------------------
# symmetric_difference()
# Description: Returns elements that are present
# in either set but not in both.
# --------------------------------------------------
print("Symmetric Difference:", setA.symmetric_difference(setB))

# --------------------------------------------------
# issubset()
# Description: Returns True if all elements of one
# set are present in another set.
# --------------------------------------------------
print("Is {3,4} subset of setB?", {3,4}.issubset(setB))

# --------------------------------------------------
# issuperset()
# Description: Returns True if a set contains all
# elements of another set.
# --------------------------------------------------
print("Is setB superset of {3,4}?", setB.issuperset({3,4}))

# --------------------------------------------------
# isdisjoint()
# Description: Returns True if two sets have
# no common elements.
# --------------------------------------------------
print("Are {10,11} and setB disjoint?", {10,11}.isdisjoint(setB))

# --------------------------------------------------
# intersection_update()
# Description: Updates the original set by keeping
# only the common elements.
# --------------------------------------------------
temp1 = setA.copy()
temp1.intersection_update(setB)
print("After intersection_update():", temp1)

# --------------------------------------------------
# difference_update()
# Description: Removes all elements from the
# original set that are also present in another set.
# --------------------------------------------------
temp2 = setA.copy()
temp2.difference_update(setB)
print("After difference_update():", temp2)

# --------------------------------------------------
# symmetric_difference_update()
# Description: Updates the original set with
# elements that are not common in both sets.
# --------------------------------------------------
temp3 = setA.copy()
temp3.symmetric_difference_update(setB)
print("After symmetric_difference_update():", temp3)

# --------------------------------------------------
# clear()
# Description: Removes all elements from the set,
# making it empty.
# --------------------------------------------------
temp3.clear()
print("After clear():", temp3)


# some conditions in lists 

# condition 1 


list1 = [10, 20, 30]

list2 = list1

list1[0] = 100

print("List1:", list1)
print("List2:", list2) 


# codition 2 
list11 = [10, 20, 30]

list22 = list1.copy()

list1[0] = 100

print("List1:", list1)
print("List2:", list2)

