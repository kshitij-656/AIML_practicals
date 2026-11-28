# 1. Import libraries
import pandas as pd
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from xgboost import XGBClassifier


# 2. Load the same Iris.csv used in Question 8
data = pd.read_csv("Que 8/Iris.csv")
X = data.drop(columns="species")
y = data["species"].map({"setosa": 0, "versicolor": 1, "virginica": 2})

# 3. Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# 4. Set up the boosting models and both voting methods
models = {
    "AdaBoost": AdaBoostClassifier(n_estimators=50, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, random_state=42),
    "XGBoost": XGBClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, objective="multi:softprob",
        eval_metric="mlogloss", n_jobs=1, random_state=42
    ),
}

# Hard voting counts class predictions. Soft voting averages probabilities.
boosters = [(name, model) for name, model in models.items()]
models["Hard Voting"] = VotingClassifier(estimators=boosters, voting="hard")
models["Soft Voting"] = VotingClassifier(estimators=boosters, voting="soft")

# 5. Cross-validate, train and test each model
folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
results = []
for name, model in models.items():
    cv_f1 = cross_val_score(model, X_train, y_train, cv=folds, scoring="f1_macro").mean()
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    p, r, f1, _ = precision_recall_fscore_support(y_test, pred, average="macro", zero_division=0)
    results.append((name, cv_f1, accuracy_score(y_test, pred), p, r, f1))
    print(f"{name} confusion matrix (rows = actual, columns = predicted):")
    print(confusion_matrix(y_test, pred), "\n")

# 6. Compare the scores
columns = ["Model", "CV macro F1", "Test accuracy", "Test macro precision",
           "Test macro recall", "Test macro F1"]
scores = pd.DataFrame(results, columns=columns)
best = scores["Test macro F1"].max()
print(f"Iris dataset | Train: {len(y_train)} | Test: {len(y_test)}")
print(scores.round(3).to_string(index=False))
print("Highest test macro F1:", ", ".join(scores.loc[scores["Test macro F1"] == best, "Model"]))
