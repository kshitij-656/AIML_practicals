# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# 2. Load the loan dataset
data = pd.read_csv("Que 6/train.csv")

# 3. Clean missing values and encode text columns
data = data.drop(columns=["Loan_ID"], errors="ignore").dropna()
data["Loan_Status"] = data["Loan_Status"].map({"Y": 1, "N": 0})
data = pd.get_dummies(data, drop_first=True)

x = data.drop(columns=["Loan_Status"]).values
y = data["Loan_Status"].values

# 4. Split data into train and test sets
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# 5. Train Decision Tree model
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(x_train, y_train)

# 6. Predict on test data
y_pred = model.predict(x_test)

# 7. Evaluate model performance
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nAccuracy :", round(accuracy_score(y_test, y_pred), 2))
print("Precision:", round(precision_score(y_test, y_pred), 2))
print("Recall   :", round(recall_score(y_test, y_pred), 2))
print("F1-Score :", round(f1_score(y_test, y_pred), 2))