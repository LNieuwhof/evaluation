import json
'''
Create dictonary

Create a program to manage students and their marks.

Requirements:
*1. Create a list of dictionaries.
*2. Each student needs a name, age and mark.
*3. Add a new student.
*4. Display all students.
*5. Search for a student by name.
*6. Calculate the average mark.
*7. Find the student with the highest mark.
*8. Save everything to JSON.
*9. Load the data when the program starts.
'''
menu_items = ("Add", "View", "Search", "Calculate", "Highest Mark", "EXIT")
path = "testing/student.json"

def menu():
    print("="*20)
    print('   Student Marks')
    print("="*20)
    for i, m in enumerate(menu_items, start=1):
        print(f"{i}. {m}")
    print("="*20)

with open(path) as file:
     students = json.load(file)

def save():
    with open(path,"w") as file:
      json.dump(students, file, indent=2)

def add_student(name,age,mark):
    students.append({"name":name,"age":age,"mark":mark})

def display_all():
    for s in students:
        print(s['name'])

def search_student(name):
    for s in students:
        if name == s["name"]:
            print(f"Name: {s["name"]} has been found.")

def calculate():
    mark=0
    for s in students:
        mark += s["mark"] / len(students)

    print(mark)

def highest():
    highest = 0

    for student in students:
        if student["mark"] > highest:
            highest = student["mark"]
            sname = student["name"]
    return highest, sname

while True:
    menu()
    choice = input("Make a selection! : ")

    if int(choice) in [6]:
        break
    if int(choice) in [1]:
        name = input("Enter name:")
        age = input("Enter Age:")
        mark = input("Enter mark:")
        add_student(name,age,mark)
    if int(choice) in [2]:
        display_all()
    if int(choice) in [3]:
       name = input("Enter name:")
       search_student(name)
    if int(choice) in [4]:
        calculate()
    if int(choice) in [5]:
        highest()
        mark , sname = highest()
        print("\nHighest mark:", mark)
        print("Name:", sname)


#add_student("Debby",56,90)
#display_all()
#search_student("Koos")
#calculate()
# mark, sname = highest()
# print("Highest mark:", mark)
# print("Name:", sname)
# save()
#print(students)