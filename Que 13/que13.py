# 1. Import libraries
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import davies_bouldin_score, silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.model_selection import KFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


INCOME = "Annual Income (k$)"
SPENDING = "Spending Score (1-100)"


# 2. Define the clustering scores
def score_partitions(model, X):
    labels = model.predict(X)
    if not 2 <= len(set(labels)) < len(X):
        return np.nan, np.nan
    X_scaled = model[0].transform(X)
    return silhouette_score(X_scaled, labels), davies_bouldin_score(X_scaled, labels)


# 3. Load income and spending scores
customers = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 13\Mall_Customers.csv")
customers = customers[[INCOME, SPENDING]].dropna()

# 4. Split data into train and test sets
train, test = train_test_split(customers, test_size=0.2, random_state=42)

# 5. Compare the two models using five-fold validation and a test set
models = {
    "K-Means": KMeans(n_clusters=5, n_init=10, random_state=42),
    "Gaussian mixture": GaussianMixture(n_components=5, n_init=5, random_state=42),
}
folds = KFold(n_splits=5, shuffle=True, random_state=42)
results = []
for name, algorithm in models.items():
    model = make_pipeline(StandardScaler(), algorithm)
    cv_scores = []
    for fit_rows, val_rows in folds.split(train):
        model.fit(train.iloc[fit_rows])
        cv_scores.append(score_partitions(model, train.iloc[val_rows]))
    cv_silhouette, cv_db = np.nanmean(cv_scores, axis=0)

    model.fit(train)
    test_silhouette, test_db = score_partitions(model, test)
    results.append((name, cv_silhouette, cv_db, test_silhouette, test_db))

scores = pd.DataFrame(results, columns=[
    "Model", "CV silhouette", "CV Davies-Bouldin", "Test silhouette", "Test Davies-Bouldin"
])
print(f"Train customers: {len(train)} | Test customers: {len(test)}")
print("Five-fold CV on the training set. Higher silhouette and lower Davies-Bouldin are better.")
print(scores.round(3).to_string(index=False))

# 6. Refit the best model and rank the customer segments
best = scores.loc[scores["CV silhouette"].idxmax(), "Model"]
model = make_pipeline(StandardScaler(), models[best])
labels = model.fit(customers).predict(customers)
groups = customers.assign(cluster=labels).groupby("cluster")
profiles = groups.mean().assign(customers=groups.size()).sort_values(SPENDING, ascending=False)
print(f"\nCustomer segments from {best}, ranked by average spending score:")
print(profiles.round(2).to_string())
print(f"Highest-spending segment: cluster {profiles.index[0]}.")
print("Spending score is a proxy for customer value. The dataset has no profit figures.")
