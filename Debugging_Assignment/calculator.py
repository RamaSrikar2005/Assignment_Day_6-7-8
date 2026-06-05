marks = []

for i in range(5):
    mark = int(input(f"Enter mark {i+1}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("\nResults")
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

# BUG 1 - RUNTIME ERROR
# Type  : ZeroDivisionError
# Cause : Average is calculated by dividing by 0, which is not allowed in Python.
# Fix   : Divide by the number of marks using len(marks).

# BUGGY CODE:
"""marks = []

for i in range(5):
    marks.append(int(input("Enter mark: ")))

average = sum(marks) / 0

print("Average:", average)"""


# FIXED CODE:

"""marks = []

for i in range(5):
    marks.append(int(input("Enter mark: ")))

average = sum(marks) / len(marks)

print("Average:", average)"""



# BUG 2 - LOGICAL ERROR
# Type  : Logical Error
# Cause : min() is used when finding the highest mark, resulting in the lowest mark being displayed
# Fix   : Replace min() with max().

# BUGGY CODE:
"""marks = [70, 80, 90, 60, 50]

highest = min(marks)

print("Highest Marks:", highest)"""


# FIXED CODE:

"""marks = [70, 80, 90, 60, 50]

highest = max(marks)

print("Highest Marks:", highest)"""