# Using the "r+" Notruncating
f = open("demo.py","r+")
f.write("abc")
f.close()

#using the w+ truncating
f = open("demo.py","w+")
f.write("abc")
# print(f.read())
f.close()

# #using the a+ Notruncating
f = open("demo.py","a+")
f.write("OK")
print(f.read())
f.close()

#Using the "with" syntax
with open("demo.py","r") as f: #reading the file
    data = f.read()
    print(data)

with open("demo.py","w") as f:
    f.write("My name is Nira Khanal")


#Deleting a file
import os
os.remove("demo.py")