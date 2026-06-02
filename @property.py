class Student:
    def __init__(self,phy,chem,math):
        self.math = math
        self.phy = phy
        self.chem = chem

    @property
    def percentage(self):
        return str((self.phy + self.math + self.chem )/3) + "%" 

stu1 = Student(90, 50, 95)
print(stu1.percentage)

stu1.phy = 90 
print(stu1.percentage)