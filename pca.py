# from scratch
import matplotlib.pyplot as plt         
from sklearn.datasets import load_iris   

iris = load_iris()
X = iris.data.tolist()
y = iris.target.tolist()
n, d = len(X), len(X[0])

# Step 1: Standardize the data
for j in range(d):
    mean = sum(row[j] for row in X) / n
    std = (sum((row[j] - mean) ** 2 for row in X) / n) ** 0.5
    for row in X:
        row[j] = (row[j] - mean) / std

# Step 2: Calculate covariance matrix
cov = [[sum(row[i] * row[j] for row in X) / (n - 1) for j in range(d)]
       for i in range(d)]

# Step 3: Eigenvalues and eigenvectors (power iteration)
def multiply(A, v):
    return [sum(a * b for a, b in zip(row, v)) for row in A]

eigenvalues, eigenvectors = [], []
A = [row[:] for row in cov]
for k in range(d):
    v = [1.0] * d
    for _ in range(1000):
        w = multiply(A, v)
        length = sum(a * a for a in w) ** 0.5
        v = [a / length for a in w]
    value = sum(a * b for a, b in zip(v, multiply(A, v)))
    eigenvalues.append(value)
    eigenvectors.append(v)
    # remove this component, so the next largest is found
    A = [[A[i][j] - value * v[i] * v[j] for j in range(d)] for i in range(d)]

# Steps 4 and 5: already in descending order, so take the first two
components = eigenvectors[:2]

# Step 6: Transform the data
X_pca = [multiply(components, row) for row in X]

# Step 7: Visualize the data
for i in range(3):
    plt.scatter([p[0] for p, t in zip(X_pca, y) if t == i],
                [p[1] for p, t in zip(X_pca, y) if t == i],
                label=iris.target_names[i])

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA on Iris Dataset")
plt.legend()
plt.grid()
plt.savefig("pca_iris.png", dpi=130)
plt.show()

print("Original Shape:", (n, d))
print("Reduced Shape:", (len(X_pca), len(X_pca[0])))
print("Eigenvalues:", [round(v, 4) for v in eigenvalues])




# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.datasets import load_iris

# # Load Iris dataset
# iris = load_iris()
# X = iris.data
# y = iris.target

# # Step 1: Standardize the data
# mean = np.mean(X, axis=0)
# std = np.std(X, axis=0)

# X = (X - mean) / std

# # Step 2: Calculate covariance matrix
# cov_matrix = np.cov(X.T)

# # Step 3: Calculate eigenvalues and eigenvectors
# eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

# # Step 4: Sort eigenvalues in descending order
# indices = np.argsort(eigenvalues)[::-1]

# eigenvectors = eigenvectors[:, indices]

# # Step 5: Select first two principal components
# components = eigenvectors[:, :2]

# # Step 6: Transform the data
# X_pca = np.dot(X, components)

# # Step 7: Visualize the data
# for i in range(3):
#     plt.scatter(X_pca[y == i, 0],
#                 X_pca[y == i, 1],
#                 label=iris.target_names[i])

# plt.xlabel("Principal Component 1")
# plt.ylabel("Principal Component 2")
# plt.title("PCA on Iris Dataset")
# plt.legend()
# plt.grid()
# plt.show()

# print("Original Shape:", X.shape)
# print("Reduced Shape:", X_pca.shape)
# print("Eigenvalues:", eigenvalues[indices])
