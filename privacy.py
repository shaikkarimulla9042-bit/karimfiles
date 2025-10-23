class Employee:
    def __init__(self,name,salary):
        self.name = name
        self._salary = salary
    def show_salary(self):
        print("salary:",self._salary)
emp = Employee("vikram",2002020)
print(emp.name)
emp.show_salary()
        
