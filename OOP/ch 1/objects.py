class Student:

    def __init__(self, name):
        self.name = name
    def introduce(self):
        print(f"Hello, my name is {self.name}.")


Student1 = Student("Alice")
Student1.introduce()
Student2 = Student("Bob")
Student2.introduce()