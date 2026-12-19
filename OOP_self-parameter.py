#Self_parameter
#Use the word myobject and abc instead of self
#Code
class Person:
    def __init__(myobject,name,age):
        myobject.name = name 
        myobject.age = age
    def greet(abc):
        print("Heloo, my name is" + abc.name)
p1 = Person("Emil",45)
p1.greet()  

#Accessing properties with self
#Access multiple properties using self:
#Code:
class Car:
    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print(f"{self.year}{self.brand}{self.model}")
car1 = Car("Toyota","Corolla",2020)
car1.display_info()            

#Calling methods with self:
#Call one method from another method using self:-
#Code:-
class Person:
    def __init__(self,name):
        self.name = name
    def greet(self):
        return "Hello," + self.name
    def welcome(self):
        message = self.greet()
        print(message + "!Welcome to our website.")
p1 = Person("Nira")
p1.welcome()        

