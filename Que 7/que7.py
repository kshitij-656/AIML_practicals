# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# 2. Load the SMS dataset
data = pd.read_csv(
    r"C:\sarthak\code\college_codes\Aiml\SABO\Que 7\spam.csv",
    encoding="latin-1"
)[["v1", "v2"]]
data.columns = ["label", "message"]

# 3. Preprocess data (encode labels)
data["label"] = data["label"].map({"ham": 0, "spam": 1})
x = data["message"]
y = data["label"]

# 4. Split data into train and test sets
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=42
)

# 5. Convert text to word count features
vec = CountVectorizer()
x_train_vec = vec.fit_transform(x_train)
x_test_vec = vec.transform(x_test)

# 6. Train Multinomial Naive Bayes model
model = MultinomialNB()
model.fit(x_train_vec, y_train)

# 7. Predict on test data
y_pred = model.predict(x_test_vec)

# 8. Evaluate model performance
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nAccuracy :", round(accuracy_score(y_test, y_pred), 2))
print("Precision:", round(precision_score(y_test, y_pred), 2))
print("Recall   :", round(recall_score(y_test, y_pred), 2))
print("F1-Score :", round(f1_score(y_test, y_pred), 2))

# 9. Predict on user input SMS
msg = input("\nEnter an SMS message to test: ")
msg_vec = vec.transform([msg])
pred = model.predict(msg_vec)[0]

if pred == 1:
    print("Prediction: SPAM")
else:
    print("Prediction: HAM (Not Spam)")
