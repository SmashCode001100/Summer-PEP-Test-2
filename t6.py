# Question 6
#  Write a complete program that does all of the following: a) Creates a module called student_utils.py with: •  A function get_grade(avg) that returns grade using default argument for pass_mark=40 •  A function calculate_average(*marks) using *args b) In the main program, import student_utils and: •  Accept details for 3 students (name, 3 subject marks) from the user •  Calculate average and grade for each student •  Use exception handling to catch invalid marks (non-numeric or < 0 or > 100) c) Write the report to a text file 'report.txt' in this format: Name: Priya | Average: 87.33 | Grade: A Name: Raj   | Average: 54.00 | Grade: C d) Also save all student data to a JSON file 'students.json' e) Read back both files and print their contents to the console f) Use readlines() to read 'report.txt' line by line and print each line with its line number
import student_utils
import json

student_data = []
for _ in range(3):
    name = input("Enter student name: ")
    marks = []
    for i in range(3):
        while True:
            try:
                mark = float(input(f"Enter mark for subject {i+1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Invalid mark. Please enter a value between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
    average = student_utils.calculate_average(*marks)
    grade = student_utils.get_grade(average)
    student_data.append({
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade
    })

with open("report.txt", "w") as f:
    for student in student_data:
        f.write(f"Name: {student['name']} | Average: {student['average']:.2f} | Grade: {student['grade']}\n")

with open("students.json", "w") as f:
    json.dump(student_data, f)

print("Contents of 'report.txt':")
with open("report.txt", "r") as f:
    lines = f.readlines()
    for i, line in enumerate(lines, start=1):
        print(f"{i}: {line.strip()}")

print("\nContents of 'students.json':")
with open("students.json", "r") as f:
    data = json.load(f)
    for student in data:
        print(student)