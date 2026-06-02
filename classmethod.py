#class Person:
   # def changeName(self, name):
      #self.__class__.name = "Rahul"

#p1 = Person()
#p1.changeName("ghost")
#print(p1.name) 
#print(Person.name)       


#by class method
class Person:
    name = "anonymous"

    @classmethod
    def changeName(cls, name):
        cls.name = name

p1 = Person()
p1.changeName("ghost")  
print(p1.name)
print(Person.name)      