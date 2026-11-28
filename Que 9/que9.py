# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 2. Load the student scores dataset
data = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 9\student_scores.csv")

# 3. Separate study hours from scores
x = data[["Hours"]]
y = data["Scores"]

# 4. Split data into train and test sets
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# 5. Train the linear regression model
model = LinearRegression()
model.fit(x_train, y_train)

# 6. Predict test scores
y_pred = model.predict(x_test)
print(f"Score = {model.intercept_:.2f} + {model.coef_[0]:.2f} * Hours")
results = pd.DataFrame({
    "Hours": x_test["Hours"],
    "Actual score": y_test,
    "Predicted score": y_pred.round(2)
})
print(results.to_string(index=False))

# 7. Evaluate model performance
mse = mean_squared_error(y_test, y_pred)
print(f"\nMAE: {mean_absolute_error(y_test, y_pred):.3f}")
print(f"MSE: {mse:.3f}")
print(f"RMSE: {mse ** 0.5:.3f}")
print(f"R-squared: {r2_score(y_test, y_pred):.3f}")

# 8. Predict a score for the hours entered
hours = float(input("\nEnter study hours [9.25]: ") or 9.25)
score = model.predict(pd.DataFrame({"Hours": [hours]}))[0]
print(f"Predicted score for {hours:g} study hours: {score:.2f}")
