class Student:
    name = "Sultan"

    def __init__(self, name):
        self.name = name
        print(self)
        print("Student object created")

s1 = Student("Alice")
print(s1)
print(s1.name)