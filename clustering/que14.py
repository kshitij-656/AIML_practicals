# 1. Import libraries
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def score_clusters(model, data):
    labels = model.predict(data)
    scaled = model[0].transform(data)
    return silhouette_score(scaled, labels)


# 2. Load the dataset and select the numeric features
income = "Annual Income (k$)"
spending = "Spending Score (1-100)"
data = pd.read_csv("Que 14/Mall_Customers.csv")
customers = data[[income, spending]].dropna()

# 3. Split data into train and test sets
train, test = train_test_split(customers, test_size=0.2, random_state=42)
folds = KFold(n_splits=5, shuffle=True, random_state=42)

# 4. Scale the data and compare the two clustering models
algorithms = {
    "K-Means": KMeans(n_clusters=5, n_init=10, random_state=42),
    "Gaussian Mixture": GaussianMixture(n_components=5, n_init=5, random_state=42),
}
models = {}
results = []
for name, algorithm in algorithms.items():
    # The scaler is fitted separately on each training fold.
    model = make_pipeline(StandardScaler(), algorithm)
    cv_score = cross_val_score(model, train, cv=folds, scoring=score_clusters).mean()
    model.fit(train)
    test_score = score_clusters(model, test)
    results.append([name, cv_score, test_score])
    models[name] = model

# 5. Evaluate both models using silhouette scores
scores = pd.DataFrame(results, columns=["Model", "5-fold CV silhouette", "Test silhouette"])
print(f"Training customers: {len(train)} | Test customers: {len(test)}")
print(scores.round(3).to_string(index=False))

# 6. Refit the best model and find the highest-spending group
best = scores.loc[scores["5-fold CV silhouette"].idxmax(), "Model"]
labels = models[best].fit(customers).predict(customers)
groups = customers.assign(cluster=labels).groupby("cluster")
profiles = groups.mean().assign(Customers=groups.size())
profiles = profiles.sort_values(spending, ascending=False)
print(f"\nCustomer groups from {best}:")
print(profiles.round(2).to_string())
print("Highest-spending group: cluster", profiles.index[0])
print("Spending score indicates customer value. The dataset does not record profit.")
