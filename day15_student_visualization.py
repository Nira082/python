import matplotlib.pyplot as plt

students = ["Ram", "Sita", "Hari", "Gita", "Nita"]
marks = [70, 85, 60, 95, 80]

# Create bar chart
plt.bar(students, marks)

# Add title and labels
plt.title("Student Marks Analysis")
plt.xlabel("Student Names")
plt.ylabel("Student Marks")

# Display chart
plt.show()

# Calculate average
average = sum(marks) / len(marks)

print("Average Marks:", average)