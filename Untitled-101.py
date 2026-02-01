def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 75:
        return 'B'
    elif mark >= 50:
        return 'C'
    else:
        return 'Fail'

num_students = int(input("Enter the number of students (N): "))
marks = []
for i in range(num_students):
    mark = int(input(f"Enter mark for student {i + 1}: "))
    marks.append(mark)

grade_counts = {'A': 0, 'B': 0, 'C': 0, 'Fail': 0}
print("\n--- Student Grades ---")
for i, mark in enumerate(marks):
    grade = get_grade(mark)
    print(f"Student {i + 1} (Mark: {mark}): Grade {grade}")
    if grade in grade_counts:
        grade_counts[grade] += 1

print("\n--- Grade Summary ---")
for grade, count in grade_counts.items():
    print(f"Grade {grade}: {count} students")