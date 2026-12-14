def calculate_total(Math ,Science ,Computer):
    total = Math+Science+Computer
    return total
def calculate_average(total):
    Average = total/3
    return Average
Name = input("Enter your name:")
Math = int(input("Enter your math marks:"))
Science = int(input("Enter your science marks:"))
Computer = int(input("Enter your computer marks:"))

Total = calculate_total(Math,Science,Computer)
Average = calculate_average(Total)

print("Student Name:", Name)
print("Total Marks:", Total)
print("Average Marks", Average)

