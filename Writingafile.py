#If we don't have any file we can create file by using following code:
#f = open("demo.py","w")
#f.close()

f = open("demo.py","w")
f.write("This is my new line") #overwrite a entire file

f = open("demo.py","a")
f.write("\nAnd we have another line also.")  #adds to the files
