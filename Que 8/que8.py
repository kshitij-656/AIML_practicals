# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# 2. Load the loan dataset
data = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 8\train.csv")

# 3. Separate applicant details from the loan decision
data = data[data["Loan_Status"].isin(["Y", "N"])]
x = data.drop(columns=["Loan_ID", "Loan_Status"], errors="ignore")
y = data["Loan_Status"]

# 4. Split data into train and test sets
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

# 5. Fill missing values and encode categories
numbers = x_train.select_dtypes(include="number").columns
categories = x_train.select_dtypes(exclude="number").columns

category_steps = make_pipeline(
    SimpleImputer(strategy="most_frequent"),
    OneHotEncoder(handle_unknown="ignore")
)
preprocess = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numbers),
    ("categories", category_steps, categories)
])
x_train = preprocess.fit_transform(x_train)
x_test = preprocess.transform(x_test)

# 6. Train the decision tree
model = DecisionTreeClassifier(max_depth=4, min_samples_leaf=5, random_state=42)
model.fit(x_train, y_train)

# 7. Predict on test data
y_pred = model.predict(x_test)

# 8. Evaluate model performance (Y = approved)
print("Confusion Matrix (N, Y):\n", confusion_matrix(y_test, y_pred, labels=["N", "Y"]))
print("\nAccuracy :", round(accuracy_score(y_test, y_pred), 3))
print("Precision:", round(precision_score(y_test, y_pred, pos_label="Y", zero_division=0), 3))
print("Recall   :", round(recall_score(y_test, y_pred, pos_label="Y", zero_division=0), 3))
print("F1-Score :", round(f1_score(y_test, y_pred, pos_label="Y", zero_division=0), 3))
