"""
Basic ML Implementation
-----------------------
1. Load a dataset (Iris flowers, bundled with scikit-learn - no download needed)
2. Train a simple model (Decision Tree classifier)
3. Make predictions on unseen data
4. Show the output (accuracy, confusion matrix, sample predictions)
"""

<<<<<<< HEAD
=======
# scikit-learn provides the dataset, the model, the train/test split and the metrics.
>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def load_dataset():
    """Step 1: Load the dataset and split it into training and testing parts."""
<<<<<<< HEAD
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.3, stratify=iris.target
    )
=======
    # load_iris() returns a Bunch object: .data (features), .target (labels as 0/1/2),
    # .feature_names, and .target_names (the flower species names).
    iris = load_iris()

    # Split 70% for training and 30% for testing.
    # stratify=iris.target keeps the same class proportions in both splits.
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.3, stratify=iris.target
    )

    # Print a summary of the dataset so the user can see what was loaded.
>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    print("=" * 60)
    print("STEP 1: Load Dataset")
    print("=" * 60)
    print(f"Dataset        : Iris (flower measurements)")
    print(f"Features       : {', '.join(iris.feature_names)}")
    print(f"Classes        : {', '.join(iris.target_names)}")
    print(f"Total samples  : {len(iris.data)}")
    print(f"Training set   : {len(X_train)} samples")
    print(f"Testing set    : {len(X_test)} samples")
<<<<<<< HEAD
=======

    # Return the full dataset object (needed for names later) and the four split arrays.
>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    return iris, X_train, X_test, y_train, y_test


def train_model(X_train, y_train):
    """Step 2: Train a simple model."""
<<<<<<< HEAD
    model = DecisionTreeClassifier(max_depth=3)
    model.fit(X_train, y_train)
=======
    # A decision tree that asks at most 3 questions (levels) before deciding.
    # Limiting the depth keeps the model simple and helps avoid overfitting.
    model = DecisionTreeClassifier(max_depth=3)

    # fit() learns the decision rules from the training data only.
    model.fit(X_train, y_train)

>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    print("\n" + "=" * 60)
    print("STEP 2: Train Model")
    print("=" * 60)
    print(f"Model          : {type(model).__name__} (max_depth=3)")
    print(f"Training done  : learned from {len(X_train)} samples")
    return model


def make_predictions(model, X_test, y_test, iris):
    """Step 3: Predict the classes of unseen test flowers."""
<<<<<<< HEAD
    predictions = model.predict(X_test)
    print("\n" + "=" * 60)
    print("STEP 3: Make Predictions")
    print("=" * 60)
    print(f"{'#':<4}{'Actual':<14}{'Predicted':<14}{'Result'}")
    print("-" * 46)
    for i in range(min(10, len(X_test))):
        actual = iris.target_names[y_test[i]]
        predicted = iris.target_names[predictions[i]]
        result = "OK" if actual == predicted else "WRONG"
        print(f"{i + 1:<4}{actual:<14}{predicted:<14}{result}")
=======
    # Predict a class (0, 1 or 2) for every test flower. The model never saw these during training.
    predictions = model.predict(X_test)

    print("\n" + "=" * 60)
    print("STEP 3: Make Predictions")
    print("=" * 60)
    # Table header: column titles padded to fixed widths so the rows line up.
    print(f"{'#':<4}{'Actual':<14}{'Predicted':<14}{'Result'}")
    print("-" * 46)

    # Show only the first 10 predictions to keep the output short.
    for i in range(min(10, len(X_test))):
        # Convert the numeric labels into species names (e.g. 0 -> "setosa").
        actual = iris.target_names[y_test[i]]
        predicted = iris.target_names[predictions[i]]

        # Mark each row as OK if the prediction matches the true species, otherwise WRONG.
        result = "OK" if actual == predicted else "WRONG"
        print(f"{i + 1:<4}{actual:<14}{predicted:<14}{result}")

>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    print(f"... ({len(X_test)} predictions made in total)")
    return predictions


def show_output(y_test, predictions, iris):
    """Step 4: Show the evaluation of the model."""
<<<<<<< HEAD
    accuracy = accuracy_score(y_test, predictions)
=======
    # Accuracy = fraction of test predictions that were correct, here shown as a percentage.
    accuracy = accuracy_score(y_test, predictions)

>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    print("\n" + "=" * 60)
    print("STEP 4: Output")
    print("=" * 60)
    print(f"Accuracy       : {accuracy * 100:.2f}%")
<<<<<<< HEAD
    print("\nConfusion matrix (rows = actual, columns = predicted):")
    print(f"{'':<12}" + "".join(f"{name:<12}" for name in iris.target_names))
    for name, row in zip(iris.target_names, confusion_matrix(y_test, predictions)):
        print(f"{name:<12}" + "".join(f"{value:<12}" for value in row))
=======

    # Confusion matrix: row = true species, column = predicted species.
    # A value on the diagonal means a correct prediction; off-diagonal values are mistakes.
    print("\nConfusion matrix (rows = actual, columns = predicted):")
    # Header row: an empty cell for the row labels, then one column per species name.
    print(f"{'':<12}" + "".join(f"{name:<12}" for name in iris.target_names))
    # One line per species, pairing its name with the matching row of counts.
    for name, row in zip(iris.target_names, confusion_matrix(y_test, predictions)):
        print(f"{name:<12}" + "".join(f"{value:<12}" for value in row))

    # Per-class precision, recall, F1-score and support (number of test samples per class).
>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    print("\nClassification report:")
    print(classification_report(y_test, predictions, target_names=iris.target_names))


def main():
<<<<<<< HEAD
    print("Basic ML Implementation\n")
=======
    """Run the whole pipeline: load -> train -> predict -> evaluate."""
    print("Basic ML Implementation\n")

    # Each step's output feeds the next one.
>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
    iris, X_train, X_test, y_train, y_test = load_dataset()
    model = train_model(X_train, y_train)
    predictions = make_predictions(model, X_test, y_test, iris)
    show_output(y_test, predictions, iris)


<<<<<<< HEAD
=======
# Run main() only when this file is executed directly (python main.py),
# not when it is imported from another module.
>>>>>>> 006b635 (Adding Task_4 & updating .gitignore)
if __name__ == "__main__":
    main()
