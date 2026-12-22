
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Step 1: Standardize the data
mean = np.mean(X, axis=0)
std = np.std(X, axis=0)

X = (X - mean) / std

# Step 2: Calculate covariance matrix
cov_matrix = np.cov(X.T)

# Step 3: Calculate eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

# Step 4: Sort eigenvalues in descending order
indices = np.argsort(eigenvalues)[::-1]

eigenvectors = eigenvectors[:, indices]

# Step 5: Select first two principal components
components = eigenvectors[:, :2]

# Step 6: Transform the data
X_pca = np.dot(X, components)

# Step 7: Visualize the data
for i in range(3):
    plt.scatter(X_pca[y == i, 0],
                X_pca[y == i, 1],
                label=iris.target_names[i])

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA on Iris Dataset")
plt.legend()
plt.grid()
plt.show()

print("Original Shape:", X.shape)
print("Reduced Shape:", X_pca.shape)
print("Eigenvalues:", eigenvalues[indices])
