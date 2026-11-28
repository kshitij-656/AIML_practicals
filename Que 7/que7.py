# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 2. Load the student scores dataset
data = pd.read_csv("Que 7/student_scores.csv")

# 3. Separate study hours from scores
x = data[["Hours"]].values
y = data["Scores"].values

# 4. Split data into train and test sets
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# 5. Train the linear regression model
model = LinearRegression()
model.fit(x_train, y_train)

# 6. Predict test scores
y_pred = model.predict(x_test)
print("Actual Scores   :", y_test)
print("Predicted Scores:", y_pred.round(2))

# 7. Evaluate model performance
mse = mean_squared_error(y_test, y_pred)
print("\nMAE :", round(mean_absolute_error(y_test, y_pred), 2))
print("MSE :", round(mse, 2))
print("RMSE:", round(mse ** 0.5, 2))
print("R2  :", round(r2_score(y_test, y_pred), 2))

# 8. Predict score for user input
hours = float(input("\nEnter study hours: "))
score = model.predict([[hours]])[0]
print("Predicted Score:", round(score, 2))