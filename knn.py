import matplotlib.pyplot as plt   

# Dataset
X = [[1, 2], [2, 3], [3, 3],
     [6, 5], [7, 7], [8, 8]]

y = [0, 0, 0, 1, 1, 1]

# K value
k = 3

# KNN function
def knn(X, y, test, k):

    distances = []

    # Calculate distance
    for i in range(len(X)):
        d = ((X[i][0] - test[0]) ** 2 + (X[i][1] - test[1]) ** 2) ** 0.5
        distances.append((d, y[i]))

    # Sort distances
    distances.sort()

    # Select K nearest neighbours
    neighbours = distances[:k]

    # Get their classes
    labels = [item[1] for item in neighbours]

    # Majority voting
    return max(set(labels), key=labels.count)

# Test data
test = [2, 2]

# Prediction
prediction = knn(X, y, test, k)

print("Test Point:", test)
print("Predicted Class:", prediction)

# Visualize dataset
for c in [0, 1]:
    plt.scatter([p[0] for p, label in zip(X, y) if label == c],
                [p[1] for p, label in zip(X, y) if label == c],
                label="Class " + str(c))

plt.scatter(test[0], test[1], color='red',
            marker='X', s=150, label="Test Point")

plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("KNN Classification")
plt.legend()
plt.grid()
plt.show()