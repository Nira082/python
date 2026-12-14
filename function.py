#How to create a function?
def greet():
    print("Hello! Welcome to Python.")
greet()

#Function with parameters
def greet(name):
    print("Hello", name)
greet("Nira")
greet("Ram")
greet("Sita")    

#Function with return
def add(a,b):
    result = a+b
    return result
answer = add(10,20)
print(answer)