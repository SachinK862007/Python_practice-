def student_grade_tracker():
    students = []

    n = int(input("Enter number of students: "))

    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        marks = float(input(f"Enter marks of {name}: "))
        students.append({"name": name, "marks": marks})

    print("\nStudent Records:")
    for s in students:
        print(f"{s['name']} : {s['marks']}")

    # Extract marks
    marks_list = [s['marks'] for s in students]

    # Calculate average
    average = sum(marks_list) / len(marks_list)

    # Find topper and lowest scorer
    topper = max(students, key=lambda x: x['marks'])
    lowest = min(students, key=lambda x: x['marks'])

    print("\n --- Summary Report --- ")
    print(f"Average Marks: {average:.2f}")
    print(f"Topper: {topper['name']} ({topper['marks']})")
    print(f"Lowest Scorer: {lowest['name']} ({lowest['marks']})")

# Run program
student_grade_tracker()
