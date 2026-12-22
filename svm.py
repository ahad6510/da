
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_circles

# Create circular dataset
X, y = make_circles(n_samples=100, noise=0.1,
                    factor=0.5, random_state=42)

# Convert labels to -1 and 1
y = np.where(y == 0, -1, 1)

# RBF Kernel
def kernel(x1, x2):
    return np.exp(-0.5 * np.sum((x1 - x2) ** 2))

# Parameters
C = 1
alpha = np.zeros(len(X))

# Train using simplified SMO
for epoch in range(100):
    for i in range(len(X)):
        prediction = np.sum(
            alpha * y * np.array([kernel(X[i], x) for x in X])
        )

        if y[i] * prediction < 1:
            alpha[i] = min(alpha[i] + 0.01, C)

# Prediction function
def predict(point):
    result = 0

    for i in range(len(X)):
        result += alpha[i] * y[i] * kernel(point, X[i])

    return 1 if result >= 0 else -1

# Create mesh grid
xx, yy = np.meshgrid(
    np.linspace(-1.5, 1.5, 100),
    np.linspace(-1.5, 1.5, 100)
)

# Predict grid points
Z = np.array([
    predict(np.array([x, y]))
    for x, y in zip(xx.ravel(), yy.ravel())
])

Z = Z.reshape(xx.shape)

# Visualize
plt.contourf(xx, yy, Z, alpha=0.3)
plt.scatter(X[:, 0], X[:, 1], c=y, edgecolors='black')

plt.title("Non-Linear SVM using RBF Kernel")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()
