# collections_demo.py

# 1. Store student names in a list
students = ["Alice", "Bob", "Charlie", "Diana", "Bob", "Eve"]
print("Initial List:", students)

# 2. Add elements
students.append("Frank")
students.insert(2, "Grace")
print("\nAfter Adding Elements:", students)

# 3. Remove elements
students.remove("Bob")  # removes first occurrence
print("\nAfter Removing 'Bob':", students)
popped_student = students.pop()  # removes last element
print("Popped Student:", popped_student)
print("List After Pop:", students)

# 4. Sort elements
students.sort()
print("\nSorted List:", students)

# 5. Use tuple for fixed data
fixed_students = ("TeacherA", "TeacherB", "TeacherC")
print("\nTuple (fixed, immutable):", fixed_students)

# 6. Convert list to set to remove duplicates
student_set = set(students)
print("\nSet (duplicates removed):", student_set)

# 7. Perform set operations
class_a = {"Alice", "Charlie", "Xavier"}
class_b = {"Charlie", "Eve", "Yolanda"}

# Union
union_set = class_a.union(class_b)
# Intersection
intersection_set = class_a.intersection(class_b)
# Difference
difference_set = class_a.difference(class_b)

print("\nClass A:", class_a)
print("Class B:", class_b)
print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference (A - B):", difference_set)

# 8. Iterate over collections
print("\nIterating over students list:")
for student in students:
    print("-", student)

print("\nIterating over set:")
for s in student_set:
    print("*", s)

print("\nIterating over tuple:")
for t in fixed_students:
    print("->", t)

# 9. Compare mutable vs immutable
print("\nMutable vs Immutable:")
print("List ID before change:", id(students))
students.append("NewStudent")
print("List ID after change:", id(students))
print("You see the list ID stayed the same — list is mutable.")

print("Tuple ID:", id(fixed_students))
# fixed_students[0] = "SomeoneElse"  # Uncommenting will raise error — tuple is immutable

print("\nFormatted Outputs:")
print(f"Total students (list): {len(students)}")
print(f"Unique student count (set): {len(student_set)}")
print(f"Teachers (tuple): {fixed_students}")
