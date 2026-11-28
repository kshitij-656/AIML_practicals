# 1. Import libraries
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import (average_precision_score, confusion_matrix,
                             precision_recall_fscore_support, roc_auc_score, silhouette_score)
from sklearn.preprocessing import StandardScaler


FEATURES = ["dur", "spkts", "dpkts", "sbytes", "dbytes", "rate", "sload", "dload"]


# 2. Load the flow data
train = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 10\UNSW_NB15_training-set.csv", usecols=FEATURES)
test = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 10\UNSW_NB15_testing-set.csv", usecols=FEATURES + ["label"])

# 3. Log-transform and scale the features
scaler = StandardScaler()
X_train = scaler.fit_transform(np.log1p(train[FEATURES]))
X_test = scaler.transform(np.log1p(test[FEATURES]))

# 4. Fit K-Means on the training flows
model = KMeans(n_clusters=4, n_init=10, random_state=42).fit(X_train)

# 5. Flag test flows beyond the 95th percentile of training distances
train_distance = model.transform(X_train).min(axis=1)
cutoff = np.percentile(train_distance, 95)
scores = model.transform(X_test).min(axis=1)
flagged = (scores > cutoff).astype(int)
clusters = model.predict(X_test)

# 6. Evaluate clustering and flagged flows
silhouette = silhouette_score(
    X_test, clusters, sample_size=min(len(X_test), 2000), random_state=42
)

print(f"Training flows: {len(train)} | Test flows: {len(test)}")
print(f"Training inertia: {model.inertia_:.2f}")
print(f"Test silhouette (sampled): {silhouette:.3f}")
print(f"Distance cutoff: {cutoff:.3f} | Flagged test flows: {flagged.sum()}")

# The label is used only to evaluate the results.
y = test["label"]
results = pd.DataFrame({"cluster": clusters, "attack": y})
summary = results.groupby("cluster")["attack"].agg(flows="size", attack_share="mean")
print("\nTest clusters and their labeled attack shares:")
print(summary.round(3).to_string())
print(f"Highest attack share: cluster {summary['attack_share'].idxmax()}")
print("Confusion matrix (rows = actual, columns = flagged, order = normal, attack):")
print(confusion_matrix(y, flagged, labels=[0, 1]))
precision, recall, f1, _ = precision_recall_fscore_support(
    y, flagged, average="binary", zero_division=0
)
print(f"Attack precision: {precision:.3f} | Recall: {recall:.3f} | F1: {f1:.3f}")
print(f"ROC AUC: {roc_auc_score(y, scores):.3f}")
print(f"Average precision: {average_precision_score(y, scores):.3f}")
print("Distance from a center measures unusual traffic. Attack recall shows how many attacks it caught.")
