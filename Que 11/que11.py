# 1. Import libraries
import numpy as np
import pandas as pd
from sklearn.metrics import davies_bouldin_score, pairwise_distances, silhouette_score
from sklearn.preprocessing import StandardScaler


# 2. Define K-Medoids
def kmedoids(distances, k, unique_rows, seed=42, restarts=5, max_iter=100):
    rng = np.random.default_rng(seed)
    best_cost = np.inf
    for _ in range(restarts):
        medoids = rng.choice(unique_rows, size=k, replace=False)
        for _ in range(max_iter):
            old_medoids = medoids.copy()
            labels = distances[:, old_medoids].argmin(axis=1)
            for cluster in range(k):
                # Pick the member with the smallest total distance to the group.
                members = np.flatnonzero(labels == cluster)
                totals = distances[np.ix_(members, members)].sum(axis=1)
                medoids[cluster] = members[totals.argmin()]
            if np.array_equal(medoids, old_medoids):
                break

        nearest = distances[:, medoids]
        cost = nearest.min(axis=1).sum()
        if cost < best_cost:
            best_medoids, best_labels, best_cost = medoids, nearest.argmin(axis=1), cost
    return best_medoids, best_labels, best_cost


# 3. Load and clean telecom usage data
data = pd.read_csv(r"C:\sarthak\code\college_codes\Aiml\SABO\Que 11\IndiaTelecomData.csv")
columns = ["calls_made", "data_used", "sms_sent"]
usage = data[columns].apply(pd.to_numeric, errors="coerce").dropna()
usage = usage[(usage >= 0).all(axis=1)]
if len(usage) > 2500:
    usage = usage.sample(2500, random_state=42)  # Limit the size of the distance matrix.

# 4. Scale the data and run K-Medoids
k = 3
X = StandardScaler().fit_transform(usage)
_, unique_rows = np.unique(X, axis=0, return_index=True)
if not 2 <= k <= len(unique_rows) or k >= len(usage):
    raise ValueError("Choose at least 2 clusters and fewer clusters than usable rows.")
distances = pairwise_distances(X)
medoids, labels, cost = kmedoids(distances, k, unique_rows)

# 5. Evaluate and describe the clusters
print(f"Customers clustered: {len(usage)}")
print(f"Total distance to medoids: {cost:.2f}")
print(f"Silhouette: {silhouette_score(distances, labels, metric='precomputed'):.3f}")
print(f"Davies-Bouldin: {davies_bouldin_score(X, labels):.3f}")
print("\nMedoids (actual customer usage profiles):")
print(usage.iloc[medoids].reset_index(drop=True).rename_axis("cluster").to_string())
print("\nCluster sizes and average usage for plan design:")
groups = usage.assign(cluster=labels).groupby("cluster")
averages = groups.mean()
print(averages.assign(customers=groups.size()).round(2).to_string())
for feature, cluster in averages.idxmax().items():
    print(f"Highest average {feature}: cluster {cluster}")
