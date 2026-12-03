class Student:
    name = "Sultan"

    #we can change the name of the student object by using the constructor
    def __init__(check, name):
        check.name = name
        print(check)
        print("Student object created")

s1 = Student("Alice")#setting an attribute of the object using the constructor
print(s1)
print(s1.name)