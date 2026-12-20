import numpy as np

rng = np.random.default_rng(42)

# ---------- 1. Dataset: two interleaving half-circles (make_moons-style) ----------
def make_moons(n=400, noise=0.2):
    n1 = n // 2
    t1 = np.linspace(0, np.pi, n1)
    t2 = np.linspace(0, np.pi, n - n1)
    X1 = np.c_[np.cos(t1), np.sin(t1)]
    X2 = np.c_[1 - np.cos(t2), 0.5 - np.sin(t2)]
    X = np.vstack([X1, X2]) + rng.normal(0, noise, (n, 2))
    y = np.r_[np.zeros(n1), np.ones(n - n1)].reshape(-1, 1)
    return X, y

X, y = make_moons()
idx = rng.permutation(len(X))
split = int(0.8 * len(X))
X_train, y_train = X[idx[:split]], y[idx[:split]]
X_test, y_test = X[idx[split:]], y[idx[split:]]
print(f"Dataset: {len(X_train)} train / {len(X_test)} test samples, 2 features, 2 classes\n")

# ---------- 2. Model: 2 -> 8 (tanh) -> 1 (sigmoid) ----------
class NeuralNetwork:
    def __init__(self, n_in, n_hidden, n_out, lr=0.5):
        self.W1 = rng.normal(0, np.sqrt(1 / n_in), (n_in, n_hidden))
        self.b1 = np.zeros((1, n_hidden))
        self.W2 = rng.normal(0, np.sqrt(1 / n_hidden), (n_hidden, n_out))
        self.b2 = np.zeros((1, n_out))
        self.lr = lr

    def forward(self, X):
        self.X = X
        self.h = np.tanh(X @ self.W1 + self.b1)                  # hidden layer
        self.p = 1 / (1 + np.exp(-(self.h @ self.W2 + self.b2)))  # output probability
        return self.p

    def backward(self, y):
        m = len(y)
        dz2 = (self.p - y) / m                 # gradient of BCE loss w.r.t. output logit
        dW2 = self.h.T @ dz2
        db2 = dz2.sum(axis=0, keepdims=True)
        dz1 = (dz2 @ self.W2.T) * (1 - self.h ** 2)   # backprop through tanh
        dW1 = self.X.T @ dz1
        db1 = dz1.sum(axis=0, keepdims=True)
        # gradient descent step (in-place updates)
        self.W1 -= self.lr * dW1
        self.b1 -= self.lr * db1
        self.W2 -= self.lr * dW2
        self.b2 -= self.lr * db2

def bce(p, y, eps=1e-12):
    return -np.mean(y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps))

def accuracy(p, y):
    return np.mean((p > 0.5) == y)

# ---------- 3. Training ----------
model = NeuralNetwork(n_in=2, n_hidden=8, n_out=1, lr=0.5)
print("Training (full-batch gradient descent, 3000 epochs)")
for epoch in range(1, 3001):
    p = model.forward(X_train)
    loss = bce(p, y_train)
    model.backward(y_train)
    if epoch % 500 == 0:
        print(f"  epoch {epoch:5d}   loss {loss:.4f}")

# ---------- 4. Results ----------
print(f"\nTrain accuracy: {accuracy(model.forward(X_train), y_train):.3f}")
p_test = model.forward(X_test)
print(f"Test accuracy:  {accuracy(p_test, y_test):.3f}")

print("\nSample predictions on test set:")
print("     x1      x2   true   prob   pred")
for i in range(10):
    x1, x2 = X_test[i]
    pred = int(p_test[i, 0] > 0.5)
    print(f"  {x1:6.2f}  {x2:6.2f}     {int(y_test[i, 0])}    {p_test[i, 0]:.3f}     {pred}")

print("\nPredictions for new points:")
new_points = np.array([[0.0, 0.5], [1.0, -0.3], [-1.0, 0.0], [2.0, 0.0]])
for pt, pr in zip(new_points, model.forward(new_points)):
    print(f"  {pt}  ->  class {int(pr[0] > 0.5)}  (prob {pr[0]:.3f})")