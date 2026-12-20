# Neural Network from Scratch

A small neural network, written with NumPy only, that learns to separate two interleaving half-moon shaped groups of points. It generates its own dataset, trains by gradient descent, reports train and test accuracy, and predicts the class of new points.

## Requirements

- Python 3.9 or newer
- NumPy

```bash
pip install numpy
```

## How to Run

```bash
python main.py
```

On Windows you can also run it with `py main.py`.

## What It Does

| Step | Description |
|------|-------------|
| 1. Dataset | Generates 400 two-dimensional points in two interleaving half-circles with Gaussian noise. The points are shuffled and split 80% train (320) / 20% test (80). |
| 2. Model | A network with 2 inputs, 8 hidden neurons (`tanh`) and 1 output neuron (`sigmoid`). Weights are initialised randomly and biases start at zero. |
| 3. Training | Full-batch gradient descent with a learning rate of 0.5 for 3000 epochs, minimising binary cross-entropy loss. Backpropagation is written by hand. The loss is printed every 500 epochs. |
| 4. Results | Prints train and test accuracy, the first 10 test predictions with their probabilities, and predictions for 4 new points. |

## Workflow

The program runs in four stages. Each stage uses the output of the one before it.

```
 Generate data ──► Split train/test ──► Train (3000 epochs) ──► Evaluate and predict
    │
    ├─ forward pass   (compute predictions)
    ├─ loss           (measure the error)
    ├─ backward pass  (compute gradients)
      └─ update weights (take one small step)
```

### Stage 1: Generate the dataset

`make_moons` creates 400 points in two arcs:

- Class 0 lies on the upper arc: `(cos t, sin t)`.
- Class 1 lies on the lower arc, shifted right and down: `(1 - cos t, 0.5 - sin t)`.
- Gaussian noise (standard deviation 0.2) is added to every point, so the two arcs overlap a little and the problem is not trivial.

### Stage 2: Split the data

The points are shuffled with a random permutation. The first 80% (320 points) become the training set, and the remaining 20% (80 points) become the test set. The test set is never used during training, so it measures how well the model handles unseen points.

### Stage 3: Train the network

The network has 2 inputs, 8 hidden neurons with `tanh`, and 1 output neuron with `sigmoid`. Its weights start random and its biases start at zero. Each of the 3000 epochs repeats the same four steps on the whole training set:

1. **Forward pass.** The hidden layer computes `h = tanh(X·W1 + b1)`. The output layer computes `p = sigmoid(h·W2 + b2)`, which is the predicted probability of class 1 for each point.
2. **Loss.** Binary cross-entropy measures how far the predictions are from the true labels. It is printed every 500 epochs, and it should fall over time.
3. **Backward pass.** The error is sent back through the network using the chain rule, starting from `p - y` at the output. This gives a gradient for every weight and bias. The `tanh` layer's derivative `1 - h²` is applied on the way back.
4. **Update.** Each parameter moves a small step against its gradient: `parameter -= 0.5 × gradient`. The learning rate of 0.5 sets the step size.

### Stage 4: Evaluate and predict

- The trained model predicts probabilities for the training and test sets. A probability above 0.5 is class 1, and the rest are class 0. The accuracy is the share of correct predictions.
- The first 10 test points are printed with their true label, predicted probability and predicted class.
- Four new points are passed through the model to show how it classifies data it has never seen.

## Sample Output

The script uses a fixed random seed (`42`), so the output is the same on every run:

```
Dataset: 320 train / 80 test samples, 2 features, 2 classes

Training (full-batch gradient descent, 3000 epochs)
  epoch   500   loss 0.1471
  epoch  1000   loss 0.0781
  epoch  1500   loss 0.0613
  epoch  2000   loss 0.0545
  epoch  2500   loss 0.0509
  epoch  3000   loss 0.0486

Train accuracy: 0.984
Test accuracy:  0.963
```

The output also lists the first 10 test predictions and the predictions for the new points. Predictions with probability above 0.5 are class 1, and the rest are class 0.

Because the seed is fixed, the numbers can change if you change the seed, the number of samples, the noise level, the network size or the learning rate.

## Notes

- The `make_moons` function is written by hand in `main.py`, so scikit-learn is not needed.
- The network uses NumPy arrays only. There are no ML libraries and no GPU.

## Author

Muhammad Hamza Shahid
DevSphere Internship participant.
