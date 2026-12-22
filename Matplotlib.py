#Compare Student Marks:
#Code:
import matplotlib.pyplot as plt
Students = ["Ram","Sita","Hari","Gita"]
Marks = [70,80,90,95]
plt.bar(Students,Marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

#Crate a line charts for monthly sales
#Code:
import matplotlib.pyplot as plt
Months = ["Jan","Feb","Mar","Apr","May"]
Sales = [100,150,120,200,250]
plt.plot(Months, Sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

