# Machine Learning Process
# . Loading Data
# . Data Preprocessing
# . Training a model
# . Evaluating a model
# . Making predictions

# Import necessary libraries
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Load the Iris dataset
iris_data = pd.read_csv('https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv')
# print(iris_data.head())

# Check column names first
# print("Column names:", iris_data.columns.tolist())

# Split the data into features (X) and target (y)
# Only drop 'species' column (no 'Id' column exists)
X = iris_data.drop(columns=['species'])
y = iris_data['species']

# print(X.head())

# create a ml model logistic regression
model = LogisticRegression(max_iter=1000)

# train the model
model.fit(X.values, y)

# predict using the trained model
predictions = model.predict([[5.1, 3.5, 1.4, 0.2]])
print(predictions)