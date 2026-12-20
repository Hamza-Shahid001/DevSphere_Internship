# Basic ML Implementation

A small machine learning program that loads a dataset, trains a simple model, makes predictions on unseen data, and shows the results.

## Requirements

- Python 3.9 or newer
- scikit-learn (the dataset is bundled with it, so no download is needed)

```bash
pip install scikit-learn
```

## How to Run

```bash
python main.py
```

On Windows you can also run it with `py main.py`.

## What It Does

| Step | Description |
|------|-------------|
| 1. Load Dataset | Loads the Iris flower dataset (150 samples, 4 features, 3 classes) and splits it 70% train / 30% test. The split is random and stratified, so each run may pick different test flowers. |
| 2. Train Model | Trains a `DecisionTreeClassifier` (max depth 3) on the training data. |
| 3. Make Predictions | Predicts the species of the 45 test flowers and marks each of the first 10 as OK or WRONG. |
| 4. Show Output | Prints the accuracy, confusion matrix and classification report. |

## Sample Output

The results change between runs because no `random_state` is set. Accuracy typically falls between **93% and 98%** and is never fixed. Because the test set has 45 flowers, accuracy moves in steps of about 2.22%.

Example run (accuracy 97.78%; the confusion matrix and accuracy will differ on other runs):

```
Accuracy       : 97.78%

Confusion matrix (rows = actual, columns = predicted):
            setosa      versicolor  virginica
setosa      15          0           0
versicolor  0           14          1
virginica   0           0           15
```

## Author

Muhammad Hamza Shahid
DevSphere Internship participant.
