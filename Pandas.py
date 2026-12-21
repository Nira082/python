# Project: Student Data Analyzer

# Your task is to create a program that:
# 1. Stores student names, ages and marks.
# 2. Displays all student information.
# 3. Calculates average marks.
# 4. Finds the highest marks.
# 5. Finds the lowest marks.
# 6. Displays only student names.

import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita"],
    "Age": [20, 21, 22, 20],
    "Marks": [80, 90, 75, 85]
}
df = pd.DataFrame(data)
print("STUDENT INFORMATION")
print(df)
print("\nAverage Marks:")
print(df["Marks"].mean())
print("\nHighest Marks:")
print(df["Marks"].max())
print("\nLowest Marks:")
print(df["Marks"].min())
print("\nStudent Names:")
print(df["Name"])