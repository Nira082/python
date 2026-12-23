# from sklearn.linear_model import LinearRegression
# # Training data
# hours = [[1], [2], [3], [4], [5]]
# marks = [20, 40, 60, 80, 100]
# # Create a model
# model = LinearRegression()
# # Train the model
# model.fit(hours, marks)
# # Predict marks for 6 study hours
# prediction = model.predict([[6]])
# print("Predicted Marks:", prediction[0])

#Use the NumPy mean() method to find the average speed:
import numpy
speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
x = numpy.mean(speed)
print(x)