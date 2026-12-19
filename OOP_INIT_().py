#Create a class name person,use the _init_() method to assign values for name and age.
#Code:
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
p1 = Person("Nira",24)
print(p1.name)
print(p1.age)        

#Create a class without __init__()?
#Code:
class Person:
    pass
p1 = Person()
p1.name = "Nisha"
p1.age = 26
print(p1.name)
print(p1.age)