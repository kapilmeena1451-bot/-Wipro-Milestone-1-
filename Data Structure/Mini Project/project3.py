# Project 3: Student Marks Dictionary

# Dictionary containing student names and their marks
students = {
    "Krishna": [67, 68, 69],
    "Arjun": [70, 98, 63],
    "Malika": [52, 56, 60]
}

# Take student's name as input
name = input("Enter a name: ")

# Check if the student exists
if name in students:
    marks = students[name]
    average = sum(marks) / len(marks)
    print("Average percentage mark:", average)
else:
    print("Student not found.")