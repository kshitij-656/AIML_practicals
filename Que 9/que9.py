# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix

# 2. Load the email dataset
data = pd.read_csv("Que 9/emails/emails.csv")
data = data.drop("Email No.", axis=1)

# 3. Separate features and labels
X = data.drop("Prediction", axis=1)
y = data["Prediction"]

# 4. Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Train and evaluate KNN
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
knn_pred = knn.predict(X_test)
knn_accuracy = accuracy_score(y_test, knn_pred)
print("KNN Accuracy:", knn_accuracy)
print("KNN Confusion Matrix:")
print(confusion_matrix(y_test, knn_pred))

# 6. Train and evaluate SVM
svm = SVC(kernel="linear")
svm.fit(X_train, y_train)
svm_pred = svm.predict(X_test)
svm_accuracy = accuracy_score(y_test, svm_pred)
print("\nSVM Accuracy:", svm_accuracy)
print("SVM Confusion Matrix:")
print(confusion_matrix(y_test, svm_pred))

# 7. Compare the two models
if knn_accuracy > svm_accuracy:
    print("KNN performs better")
elif svm_accuracy > knn_accuracy:
    print("SVM performs better")
else:
    print("Both models have the same accuracy")
