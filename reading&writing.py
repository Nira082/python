# Using the "r+" Notruncating
# f = open("demo.py","r+")
# f.write("abc")
# f.close()

#using the w+ truncating
f = open("demo.py","w+")
f.write("abc")
# print(f.read())
f.close()

#using the a+ Notruncating
f = open("demo.py","a+")
f.write("OK")
# print(f.read())
f.close()