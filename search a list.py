
students = ["Akshaya", "abhiram", "daisy", "pooja", "sowju"]

name = input("Enter student name: ")

for student in students:
    if student == name:
        print("Found")
        break
else:
    print("Not found")
