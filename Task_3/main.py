"""
Basic ML Implementation
-----------------------
1. Load a dataset (Iris flowers, bundled with scikit-learn - no download needed)
2. Train a simple model (Decision Tree classifier)
3. Make predictions on unseen data
4. Show the output (accuracy, confusion matrix, sample predictions)
"""

from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def load_dataset():
    """Step 1: Load the dataset and split it into training and testing parts."""
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.3, stratify=iris.target
    )
    print("=" * 60)
    print("STEP 1: Load Dataset")
    print("=" * 60)
    print(f"Dataset        : Iris (flower measurements)")
    print(f"Features       : {', '.join(iris.feature_names)}")
    print(f"Classes        : {', '.join(iris.target_names)}")
    print(f"Total samples  : {len(iris.data)}")
    print(f"Training set   : {len(X_train)} samples")
    print(f"Testing set    : {len(X_test)} samples")
    return iris, X_train, X_test, y_train, y_test


def train_model(X_train, y_train):
    """Step 2: Train a simple model."""
    model = DecisionTreeClassifier(max_depth=3)
    model.fit(X_train, y_train)
    print("\n" + "=" * 60)
    print("STEP 2: Train Model")
    print("=" * 60)
    print(f"Model          : {type(model).__name__} (max_depth=3)")
    print(f"Training done  : learned from {len(X_train)} samples")
    return model


def make_predictions(model, X_test, y_test, iris):
    """Step 3: Predict the classes of unseen test flowers."""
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
    print(f"... ({len(X_test)} predictions made in total)")
    return predictions


def show_output(y_test, predictions, iris):
    """Step 4: Show the evaluation of the model."""
    accuracy = accuracy_score(y_test, predictions)
    print("\n" + "=" * 60)
    print("STEP 4: Output")
    print("=" * 60)
    print(f"Accuracy       : {accuracy * 100:.2f}%")
    print("\nConfusion matrix (rows = actual, columns = predicted):")
    print(f"{'':<12}" + "".join(f"{name:<12}" for name in iris.target_names))
    for name, row in zip(iris.target_names, confusion_matrix(y_test, predictions)):
        print(f"{name:<12}" + "".join(f"{value:<12}" for value in row))
    print("\nClassification report:")
    print(classification_report(y_test, predictions, target_names=iris.target_names))


def main():
    print("Basic ML Implementation\n")
    iris, X_train, X_test, y_train, y_test = load_dataset()
    model = train_model(X_train, y_train)
    predictions = make_predictions(model, X_test, y_test, iris)
    show_output(y_test, predictions, iris)


if __name__ == "__main__":
    main()
