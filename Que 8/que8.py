# 1. Import libraries
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 2. Load Iris.csv and select the four measurements
data = pd.read_csv("Que 8/Iris.csv")
X = data[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
scaler = StandardScaler()
X = scaler.fit_transform(X)

# 3. Group the flowers into three clusters
model = KMeans(n_clusters=3, random_state=42, n_init=10)
model.fit(X)

# 4. Print cluster labels and centers
labels = model.labels_
print("Cluster Labels:")
print(labels)
print("Cluster Centers:")
print(model.cluster_centers_)

# 5. Plot the scaled sepal measurements
plt.scatter(X[:, 0], X[:, 1], c=labels)
plt.xlabel("Sepal Length (scaled)")
plt.ylabel("Sepal Width (scaled)")
plt.title("K-Means Clustering on Iris Dataset")
plt.show()
