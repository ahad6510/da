
import numpy as np

# Dataset
X = np.array([
    [1, 2],
    [2, 3],
    [3, 3],
    [6, 5],
    [7, 8],
    [8, 8]
])

y = np.array([0, 0, 0, 1, 1, 1])

# Calculate probability
def calculate_probability(x, mean, var):
    exponent = np.exp(-((x - mean) ** 2) / (2 * var))
    return (1 / np.sqrt(2 * np.pi * var)) * exponent

# Training
def train(X, y):
    classes = np.unique(y)
    model = {}

    for c in classes:
        data = X[y == c]

        model[c] = {
            "mean": np.mean(data, axis=0),
            "var": np.var(data, axis=0) + 1e-9,
            "prior": len(data) / len(y)
        }

    return model

# Prediction
def predict(model, X):
    predictions = []

    for x in X:
        probabilities = {}

        for c, values in model.items():
            prob = np.log(values["prior"])

            for i in range(len(x)):
                prob += np.log(calculate_probability(
                    x[i], values["mean"][i], values["var"][i]
                ))

            probabilities[c] = prob

        predictions.append(max(probabilities, key=probabilities.get))

    return predictions

# Train model
model = train(X, y)

# Test data
test = np.array([[2, 2], [7, 7]])

# Predict
result = predict(model, test)

print("Predictions:", result)
