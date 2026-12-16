#File I/O in python
f = open("elif.py","r")
data = f.read()
print(data)
print(type(data))
f.close()

#How to specify number of characters
f = open("elif.py","r")
data = f.read(90)
print(data)
f.close()