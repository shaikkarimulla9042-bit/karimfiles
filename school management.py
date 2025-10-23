# School management

# Parent class
class Person:
    def __init__(self, name, age, section, branch):
        self.Name = name
        self.Age = age
        self.Section = section
        self.Branch = branch

# Child class
class Student(Person):
    def __init__(self, name, age, section, branch, regno=4725):
        super().__init__(name, age, section, branch)
        self.RegNo = regno

    def introduce(self):
        print("My name is", self.Name)
        print("Age:", self.Age)
        print("Section:", self.Section)
        print("Branch:", self.Branch)
        print("Registration No:", self.RegNo)

# Object creation
obj = Student("Vikram", 18, "A", "IOT (CS & BT)")
obj.introduce()
