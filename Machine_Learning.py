from sklearn.linear_model import LinearRegression

# Training data
hours = [[1], [2], [3], [4], [5]]
marks = [20, 40, 60, 80, 100]

# Create a model
model = LinearRegression()

# Train the model
model.fit(hours, marks)

# Predict marks for 6 study hours
prediction = model.predict([[6]])

print("Predicted Marks:", prediction[0])