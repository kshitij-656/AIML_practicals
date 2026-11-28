# 1. Import libraries
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.ensemble import BaggingClassifier, RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


# 2. Load the built-in dataset
X, y = load_wine(return_X_y=True)

# 3. Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

# 4. Set up Bagging and Random Forest
tree = DecisionTreeClassifier()
models = {
    "Bagging": BaggingClassifier(estimator=tree, n_estimators=100, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
}

# 5. Train each model and evaluate it on the same test set
results = []
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    p, r, f1, _ = precision_recall_fscore_support(y_test, pred, average="macro", zero_division=0)
    results.append((name, accuracy_score(y_test, pred), p, r, f1))
    print(f"{name} confusion matrix (rows = actual, columns = predicted):")
    print(confusion_matrix(y_test, pred), "\n")

# 6. Compare the scores
columns = ["Model", "Accuracy", "Macro precision", "Macro recall", "Macro F1"]
scores = pd.DataFrame(results, columns=columns)
best = scores["Macro F1"].max()
print(f"Wine dataset | Train: {len(y_train)} | Test: {len(y_test)}")
print(scores.round(3).to_string(index=False))
print("Highest test macro F1:", ", ".join(scores.loc[scores["Macro F1"] == best, "Model"]))
