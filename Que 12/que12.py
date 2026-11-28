# 1. Import libraries
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.feature_extraction.text import TfidfTransformer
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import LinearSVC


# 2. Load the email dataset (pandas reads the CSV inside the ZIP)
data = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 12\emails\emails.csv")

# 3. Separate the word counts and spam labels
counts = data.drop(columns=["Prediction", "Email No."], errors="ignore")
X = csr_matrix(counts.to_numpy(dtype="float32"))
y = data["Prediction"]

# 4. Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 5. Convert word counts to TF-IDF features
tfidf = TfidfTransformer(sublinear_tf=True)
X_train = tfidf.fit_transform(X_train)
X_test = tfidf.transform(X_test)

# 6. Train and evaluate KNN and a linear SVM
models = {
    "KNN": KNeighborsClassifier(n_neighbors=5, metric="cosine", algorithm="brute"),
    "Linear SVM": LinearSVC(random_state=42),
}
results = []
print(f"Train emails: {len(y_train)} | Test emails: {len(y_test)}")
print("0 = normal, 1 = spam")
for name, model in models.items():
    pred = model.fit(X_train, y_train).predict(X_test)
    print(f"\n{name} confusion matrix (rows = actual, columns = predicted):")
    print(confusion_matrix(y_test, pred, labels=[0, 1]))
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_test, pred, average="binary", zero_division=0
    )
    results.append((name, accuracy_score(y_test, pred), precision, recall, f1))

# 7. Compare the test scores
print("\nTest performance for the spam class:")
scores = pd.DataFrame(results, columns=["Model", "Accuracy", "Precision", "Recall", "F1"])
print(scores.round(3).to_string(index=False))
best_f1 = scores["F1"].max()
print("Highest spam F1:", ", ".join(scores.loc[scores["F1"] == best_f1, "Model"]))
