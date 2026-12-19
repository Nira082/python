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