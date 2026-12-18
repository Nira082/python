# #Class & object in python
# #Class is a blueprint for creating objects.
# #Creating class
# class Student:
#     name = "Nira Khanal"
# #Creating object
# s1 = Student()
# print(s1.name)
# s2 = Student()
# print(s2.name)

# #for car
# class Car:
#     color = "Red"
#     brand = "mercedes"
# car1 = Car()
# print(car1.color)
# print(car1.brand)    

#__init__ function
class Student:
    def __init__(self,fullname):
        self.name = fullname
        print("adding new student in database")
s1 = Student("Nira")
print(s1.name)        