#simple naive bayes
# Dataset: (weather, play)
data = [("Sunny", "No"), ("Sunny", "No"), ("Overcast", "Yes"),
        ("Rainy", "Yes"), ("Rainy", "Yes"), ("Rainy", "No"),
        ("Overcast", "Yes"), ("Sunny", "No"), ("Sunny", "Yes"),
        ("Rainy", "Yes")]

test = "Sunny"
scores = {}

for c in ["Yes", "No"]:
    rows = [weather for weather, play in data if play == c]

    prior = len(rows) / len(data)               # P(class)
    likelihood = rows.count(test) / len(rows)   # P(weather | class)

    scores[c] = prior * likelihood
    print(c, "score:", round(scores[c], 2))

print("Prediction:", max(scores, key=scores.get))



# gausian naive bayes
# import math

# # Dataset
# X = [[1, 2], [2, 3], [3, 3],
#      [6, 5], [7, 8], [8, 8]]

# y = [0, 0, 0, 1, 1, 1]

# # Calculate probability
# def calculate_probability(x, mean, var):
#     exponent = math.exp(-((x - mean) ** 2) / (2 * var))
#     return (1 / math.sqrt(2 * math.pi * var)) * exponent

# # Training
# def train(X, y):
#     model = {}

#     for c in set(y):
#         data = [row for row, label in zip(X, y) if label == c]
#         columns = list(zip(*data))

#         means = [sum(col) / len(col) for col in columns]
#         variances = [sum((v - m) ** 2 for v in col) / len(col) + 1e-9
#                      for col, m in zip(columns, means)]

#         model[c] = {
#             "mean": means,
#             "var": variances,
#             "prior": len(data) / len(y)
#         }

#     return model

# # Prediction
# def predict(model, X):
#     predictions = []

#     for x in X:
#         probabilities = {}

#         for c, values in model.items():
#             prob = math.log(values["prior"])

#             for i in range(len(x)):
#                 prob += math.log(calculate_probability(
#                     x[i], values["mean"][i], values["var"][i]
#                 ))

#             probabilities[c] = prob

#         predictions.append(max(probabilities, key=probabilities.get))

#     return predictions

# # Train model
# model = train(X, y)

# # Test data
# test = [[2, 2], [7, 7]]

# # Predict
# result = predict(model, test)

# print("Predictions:", result)
