import numpy as np
import matplotlib.pyplot as plt

# Dataset
X = np.array([
    [2, 3], [3, 3], [3, 4],
    [8, 7], [8, 8], [9, 8],
    [4, 8], [5, 8], [4, 9]
], dtype=float)

# Number of clusters
k = 3

# Select initial centroids
centroids = X[[0, 3, 6]]

# K-Means algorithm
for i in range(10):

    # Calculate distance
    distances = np.zeros((len(X), k))

    for j in range(k):
        distances[:, j] = np.linalg.norm(X - centroids[j], axis=1)

    # Assign clusters
    labels = np.argmin(distances, axis=1)

    # Update centroids
    for j in range(k):
        centroids[j] = np.mean(X[labels == j], axis=0)

# Print results
print("Final Centroids:")
print(centroids)

print("Cluster Labels:")
print(labels)

# Visualize clusters
for j in range(k):
    plt.scatter(X[labels == j, 0],
                X[labels == j, 1],
                label="Cluster " + str(j+1))

# Plot centroids
plt.scatter(centroids[:, 0], centroids[:, 1],
            color='black', marker='X', s=150,
            label="Centroids")

plt.xlabel("X")
plt.ylabel("Y")
plt.title("K-Means Clustering")
plt.legend()
plt.grid()
plt.show()