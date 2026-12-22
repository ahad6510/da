
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons

# Create dataset
X, y = make_moons(n_samples=200, noise=0.08, random_state=42)

# Parameters
eps = 0.2
min_pts = 5

# Find neighbours
def get_neighbours(X, point):
    neighbours = []

    for i in range(len(X)):
        distance = np.linalg.norm(X[point] - X[i])

        if distance <= eps:
            neighbours.append(i)

    return neighbours

# DBSCAN algorithm
def dbscan(X):
    labels = [-1] * len(X)
    cluster = 0

    for i in range(len(X)):

        if labels[i] != -1:
            continue

        neighbours = get_neighbours(X, i)

        if len(neighbours) < min_pts:
            continue

        cluster += 1
        labels[i] = cluster

        queue = neighbours.copy()

        while queue:
            j = queue.pop(0)

            if labels[j] == -1:
                labels[j] = cluster

                new_neighbours = get_neighbours(X, j)

                if len(new_neighbours) >= min_pts:
                    queue.extend(new_neighbours)

    return np.array(labels)

# Apply DBSCAN
labels = dbscan(X)

# Visualize clusters
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis')

plt.title("DBSCAN Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.grid()
plt.show()

print("Cluster Labels:", np.unique(labels))
