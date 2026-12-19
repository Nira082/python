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

#Set a defult value for the age parameter:
#Code:
class Person:
    def __init__(self,name,age=18):
        self.name = name 
        self.age = age
p1 = Person("Eilina")
p2 = Person("Tina",24)
print(p1.name,p1.age)
print(p2.name,p2.age)

#Create a person class with multiple parameters:
#Code:
class Person:
    def __init__(self,name,age,city,country):
        self.name = name 
        self.age = age
        self.city = city
        self.country = country
p1 = Person("Nira",24,"Dang","Nepal")
p2 = Person("Giriraj",28,"Waterlo","Canada")
print(p1.name,p1.age,p1.city,p1.country)
print(p2.name,p2.age,p2.city,p2.country)        
