# Machine Learning Process
# . Loading Data
# . Data Preprocessing
# . Training a model
# . Evaluating a model
# . Making predictions

# Import necessary libraries
import pandas as pd
from sklearn.linear_model import LogisticRegression
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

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

# split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# standardize the features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# create a ml model logistic regression
model = LogisticRegression(max_iter=1000)

# train the model
model.fit(X_train_scaled, y_train)

# evaluate the model
y_pred = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Sample new data for predicton
new_data = np.array([
#[sepal_length, sepal_width, petal_length, petal_width],
     # Setosa (small petals)
    [5.1, 3.5, 1.4, 0.2],
    
    # Versicolor (medium petals) 
    [6.0, 2.9, 4.5, 1.5],
    
    # Virginica (large petals)
    [6.5, 3.0, 5.8, 2.2]
    ])
# Convert to DataFrame with proper column names
new_data_df = pd.DataFrame(new_data, columns=['sepal_length', 'sepal_width', 'petal_length', 'petal_width'])
new_data_scaled = scaler.transform(new_data_df)

# Make predictions
predictions = model.predict(new_data_scaled)
print("Predictions:", predictions)