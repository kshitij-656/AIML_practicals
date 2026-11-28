# 1. Import libraries
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

# 2. Load Iris.csv and select the four measurements
data = pd.read_csv("Que 8/Iris.csv")
x = data.drop(columns="species")
x = StandardScaler().fit_transform(x)

# 3. Group the flowers into three clusters
model = KMeans(n_clusters=3, n_init=10, random_state=42)
data["cluster"] = model.fit_predict(x)

# 4. Evaluate the clusters
print("Cluster sizes:\n", data["cluster"].value_counts().sort_index())
print("Inertia:", round(model.inertia_, 3))
print("Silhouette score:", round(silhouette_score(x, data["cluster"]), 3))

# Species is used only to compare the clusters after fitting.
print("\nSpecies by cluster:\n", pd.crosstab(data["species"], data["cluster"]))
