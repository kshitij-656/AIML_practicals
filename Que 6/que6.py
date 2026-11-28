# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 2. Load the IMDB reviews
data = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 6\IMDB Dataset.csv\IMDB Dataset.csv")

# 3. Preprocess and split data
x = data['review']
y = data['sentiment'].map({'negative': 0, 'positive': 1})

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=42
)

# 4. Feature extraction using TF-IDF
tfidf = TfidfVectorizer(stop_words='english')
x_train_tfidf = tfidf.fit_transform(x_train)
x_test_tfidf = tfidf.transform(x_test)

# 5. Train Logistic Regression model
model = LogisticRegression()
model.fit(x_train_tfidf, y_train)

# 6. Predict on test data
y_pred = model.predict(x_test_tfidf)

# 7. Evaluate model performance
print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 8. Predict on user input review
user_review = input("\nEnter a movie review to test: ")
user_vec = tfidf.transform([user_review])
pred = model.predict(user_vec)[0]

if pred == 1:
    print("Prediction: Positive Review")
else:
    print("Prediction: Negative Review")
