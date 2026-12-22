
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

# Dataset
X = np.array([
    [1, 2], [2, 3], [3, 3],
    [6, 5], [7, 7], [8, 8]
])

y = np.array([0, 0, 0, 1, 1, 1])

# K value
k = 3

# KNN function
def knn(X, y, test, k):

    distances = []

    # Calculate distance
    for i in range(len(X)):
        d = np.sqrt(np.sum((X[i] - test) ** 2))
        distances.append((d, y[i]))

    # Sort distances
    distances.sort()

    # Select K nearest neighbours
    neighbours = distances[:k]

    # Get their classes
    labels = [item[1] for item in neighbours]

    # Majority voting
    result = Counter(labels).most_common(1)

    return result[0][0]

# Test data
test = np.array([2, 2])

# Prediction
prediction = knn(X, y, test, k)

print("Test Point:", test)
print("Predicted Class:", prediction)

# Visualize dataset
plt.scatter(X[y == 0, 0], X[y == 0, 1],
            label="Class 0")

plt.scatter(X[y == 1, 0], X[y == 1, 1],
            label="Class 1")

plt.scatter(test[0], test[1], color='red',
            marker='X', s=150, label="Test Point")

plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("KNN Classification")
plt.legend()
plt.grid()
plt.show()
