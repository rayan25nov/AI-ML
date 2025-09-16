import numpy as np
from sklearn import model_selection
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Load data from CSV
data = np.loadtxt("Linear_Regression/data.csv", delimiter=",")

# Split X and y
x = data[:, 0].reshape(-1, 1)
y = data[:, 1]

# Check shapes
print(x.shape)
print(y.shape)

# Split data into train and test sets
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(x, y)

# Create and train Linear Regression model
alg1 = LinearRegression()
alg1.fit(X_train, Y_train)

# Check coefficients
print("Coefficient (slope):", alg1.coef_)
print("Intercept:", alg1.intercept_)

# Plot regression line with training data
m = alg1.coef_[0]
c = alg1.intercept_

x_line = np.arange(30, 70, 0.1)
y_line = m * x_line + c

plt.plot(x_line, y_line, "r")
plt.scatter(X_train, Y_train)
plt.title("Training Data and Regression Line")
plt.show()

# Plot regression line with testing data
plt.plot(x_line, y_line, "r")
plt.scatter(X_test, Y_test)
plt.title("Testing Data and Regression Line")
plt.show()

# predict the score of the training
score_test = alg1.score(X_test, Y_test)
score_train = alg1.score(X_train, Y_train)

print("R^2 for training data:", score_train)
print("R^2 for testing data:", score_test)