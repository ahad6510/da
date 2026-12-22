import matplotlib.pyplot as plt

# Data
X = [1, 2, 3, 4, 5]
Y = [2, 4, 5, 4, 5]

# Means
mean_x = sum(X) / len(X)
mean_y = sum(Y) / len(Y)

# Slope (m) and intercept (b)
top = 0
bottom = 0
for x, y in zip(X, Y):
    top += (x - mean_x) * (y - mean_y)
    bottom += (x - mean_x) ** 2

m = top / bottom
b = mean_y - m * mean_x

print("Slope:", round(m, 2))
print("Intercept:", round(b, 2))

# Predicted values
y_pred = [m * x + b for x in X]

# Graph
plt.scatter(X, Y, label="Data")
plt.plot(X, y_pred, color="red", label="Regression Line")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()
