f = open("practice1.py","w")
f.write("1,2,76,84,90,101")
f.close()

# #We have another way to do this also
# with open("practice1.py","w") as f:
#     f.write("Hi everyone\nWe are learning file I/O")
#     f.write("Using java\nI like programming in java")


# #Replace all words "java" with "python"
# with open("practice1.py","r") as f:
#     data = f.read()
#     new_data = data.replace("java","python")
#     print(new_data)   

# with open("practice1.py","w") as f:
#     f.write(new_data)
        

# #Search if the word "learning" exists in the file or not.
# word = "learning"
# with open("practice1.py","r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found")     

# #WAF to find in which line of the file does the word "learning" occur first. Print -1 if word not found.
# def check_for_line():
#     word = "learning"
#     data = True
#     line_no = 1
#     with open("practice1.py","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no +=1
#     return -1
# check_for_line()   
# 
#From a file containing number seperated by coma, print the count of even numbers.
count = 0
with open("practice1.py","r") as f:
    data = f.read()
    nums = data.split(",")
    for val in nums:
        if(int(val) % 2 == 0):
            count +=1
print(count)
