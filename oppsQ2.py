class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showDetails(self):
        print("role =", self.role)
        print("dept =", self.dept)
        print("salary =", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name 
        self.age =  age
        super().__init__("Engineer", "AI", "90,000")


engg1 = Engineer("Elon musk", 50)
engg1.showDetails()   