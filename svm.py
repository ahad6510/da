import numpy as np
import matplotlib.pyplot as plt


np.random.seed(42)


# ---------- Datasets (labels are -1 and +1) ----------
def circles(n=200):
    t = np.random.uniform(0, 2 * np.pi, n)
    y = np.where(np.arange(n) < n // 2, 1, -1)
    r = np.where(y == 1, 0.5, 1.2)
    X = np.c_[r * np.cos(t), r * np.sin(t)]
    return X + np.random.normal(0, 0.1, X.shape), y


def moons(n=200):
    t = np.random.uniform(0, np.pi, n)
    y = np.where(np.arange(n) < n // 2, 1, -1)
    X = np.where(y[:, None] == 1,
                 np.c_[np.cos(t), np.sin(t)],
                 np.c_[1 - np.cos(t), 0.5 - np.sin(t)])
    return X + np.random.normal(0, 0.1, X.shape), y


def xor(n=200):
    X = np.random.uniform(-1.5, 1.5, (n, 2))
    y = np.where(X[:, 0] * X[:, 1] > 0, 1, -1)
    return X, y


# ---------- SVM ----------
def rbf(A, B, gamma=2):
    d = ((A[:, None] - B[None]) ** 2).sum(axis=2)
    return np.exp(-gamma * d)


def train(X, y, C=10, epochs=200):
    K = rbf(X, X) + 1          # +1 acts as the bias term
    alpha = np.zeros(len(X))
    for _ in range(epochs):
        for i in range(len(X)):
            f = np.sum(alpha * y * K[i])
            # raise or lower alpha, keeping it between 0 and C
            alpha[i] = np.clip(alpha[i] + (1 - y[i] * f) / K[i, i], 0, C)
    return alpha


def decision(points, X, y, alpha):
    return (rbf(points, X) + 1) @ (alpha * y)


# ---------- Train and visualize ----------
datasets = {"Circles": circles(), "Moons": moons(), "XOR": xor()}
plt.figure(figsize=(15, 4.5))

for k, (name, (X, y)) in enumerate(datasets.items(), 1):
    alpha = train(X, y)
    acc = np.mean(np.sign(decision(X, X, y, alpha)) == y) * 100
    sv = alpha > 1e-5
    print(f"{name}: training accuracy = {acc:.1f}%, support vectors = {sv.sum()}")

    lo, hi = X.min(axis=0) - 0.3, X.max(axis=0) + 0.3
    xx, yy = np.meshgrid(np.linspace(lo[0], hi[0], 150),
                         np.linspace(lo[1], hi[1], 150))
    Z = decision(np.c_[xx.ravel(), yy.ravel()], X, y, alpha).reshape(xx.shape)

    plt.subplot(1, 3, k)
    plt.contourf(xx, yy, np.sign(Z), alpha=0.3, cmap="coolwarm")
    plt.contour(xx, yy, Z, levels=[-1, 0, 1], colors="black",
                linestyles=["--", "-", "--"])
    plt.scatter(X[:, 0], X[:, 1], c=y, cmap="coolwarm", edgecolors="black")
    plt.scatter(X[sv, 0], X[sv, 1], s=110, facecolors="none", edgecolors="green")
    plt.title(f"{name} ({acc:.1f}%)")

plt.tight_layout()
plt.savefig("nonlinear_svm.png", dpi=130)
plt.show()
