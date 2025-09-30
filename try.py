
student_grades = {
    "alice": 85,
    "bob": 92,
    "charlie": 78
}
name = input("enter student name: ")
try:
    grade = student_grades[name]
    print(f"{name} and {grade} ")
except KeyError as error:
    print(f"unexpected error {error}")