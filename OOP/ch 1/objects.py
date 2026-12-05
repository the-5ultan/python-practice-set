class Student:

    def __init__(self, name):
        self.name = name
    def introduce(self):
        print(f"Hello, my name is {self.name}.")


Student1 = Student("Alice")
Student1.introduce()
Student2 = Student("Bob")# constructor method that takes self as the first parameter
Student2.introduce()# a normal method that takes self as the first parameter