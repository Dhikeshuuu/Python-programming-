# ==========================================
# LISTS - 4 PROGRAMS
# ==========================================

# Program 1: Display list elements
fruits = ["Grapes", "Orange", "Papaya"]

for fruit in fruits:
    print(fruit)


# Program 2: Add and remove elements
numbers = [5, 15, 25, 35]

numbers.append(45)
numbers.remove(15)

print("Updated list:", numbers)


# Program 3: Find the largest and smallest number
numbers = [18, 56, 31, 94, 7]

print("Largest number:", max(numbers))
print("Smallest number:", min(numbers))


# Program 4: Calculate sum and average of list elements
numbers = [15, 25, 35, 45]

print("Total:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))


# ==========================================
# SETS - 4 PROGRAMS
# ==========================================

# Program 1: Remove duplicates
numbers = [5, 15, 5, 25, 15, 35]

unique_numbers = set(numbers)

print("Unique values:", unique_numbers)


# Program 2: Add and remove elements
fruits = {"Grapes", "Orange", "Papaya"}

fruits.add("Kiwi")
fruits.remove("Orange")

print("Updated set:", fruits)


# Program 3: Union of two sets
set1 = {10, 20, 30}
set2 = {30, 40, 50}

print("Union:", set1.union(set2))


# Program 4: Intersection and difference of two sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50}

print("Intersection:", set1.intersection(set2))
print("Difference:", set1.difference(set2))


# ==========================================
# DICTIONARIES - 4 PROGRAMS
# ==========================================

# Program 1: Display dictionary values
student = {"name": "Anil", "age": 23, "course": "Python"}

print("Student details:", student)


# Program 2: Add and update values
student = {"name": "Anil", "age": 23}

student["course"] = "Python"
student["age"] = 24

print("Updated dictionary:", student)


# Program 3: Iterate through dictionary
student = {"name": "Anil", "age": 23, "course": "Python"}

for key, value in student.items():
    print(key, ":", value)


# Program 4: Check whether a key exists
student = {"name": "Anil", "age": 23, "course": "Python"}

key = input("Enter a key: ")

if key in student:
    print("Key exists")
    print("Value:", student[key])
else:
    print("Key not found")
