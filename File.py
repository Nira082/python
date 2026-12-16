#File I/O in python
f = open("elif.py","r")
data = f.read() #reads entire file
print(data)
print(type(data))
f.close()

#How to specify number of characters
f = open("elif.py","r")
data = f.read(90)
print(data)
f.close()

#Read one line at a time
f = open("elif.py","r")
line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)
line3 = f.readline()
print(line3)
line4 = f.readline()
print(line4)
line5 = f.readline()
print(line5)
f.close()