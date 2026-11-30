
import numpy as np
import pandas as pd

from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score
)

# File locations
DATA_DIR = Path("data/processed/embeddings")
RESULTS_DIR = Path("results/accuracy")
CONFUSION_DIR = Path("results/confusion_matrices")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
CONFUSION_DIR.mkdir(parents=True, exist_ok=True)

# Load extracted data
print("Loading embeddings...")

X = np.load(DATA_DIR / "X_embeddings.npy")
y = np.load(DATA_DIR / "y_labels.npy")
folds = np.load(DATA_DIR / "folds.npy")
filenames = np.load(DATA_DIR / "filenames.npy")

print("Embedding shape:", X.shape)
print("Labels shape:", y.shape)

# Define categories
categories = [
    "car_horn",
    "crying_baby",
    "dog",
    "door_wood_knock",
    "glass_breaking",
    "siren"
]

# Verify dataset
assert len(X) == len(y) == len(folds) == len(filenames)
assert set(np.unique(y)) == set(categories)

# Create classifier pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("svm", SVC(
        kernel="rbf",
        C=1.0,
        gamma="scale"
    ))
])

# Store predictions
all_predictions = np.empty(len(y), dtype=object)
fold_results = []

print("\nSTARTING FIVE-FOLD CROSS-VALIDATION")
print("-----------------------------------")

# Train on four folds and test on the remaining fold
for fold in sorted(np.unique(folds)):

    train_indices = folds != fold
    test_indices = folds == fold

    X_train = X[train_indices]
    X_test = X[test_indices]

    y_train = y[train_indices]
    y_test = y[test_indices]

    print(f"\nTesting fold {fold}...")
    print("Training recordings:", len(X_train))
    print("Testing recordings:", len(X_test))

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    all_predictions[test_indices] = predictions

    accuracy = accuracy_score(y_test, predictions)
    macro_f1 = f1_score(
        y_test,
        predictions,
        labels=categories,
        average="macro"
    )

    fold_results.append({
        "fold": int(fold),
        "accuracy": accuracy,
        "macro_f1": macro_f1
    })

    print(f"Fold {fold} accuracy: {accuracy:.4f}")
    print(f"Fold {fold} macro F1: {macro_f1:.4f}")

# Overall evaluation
overall_accuracy = accuracy_score(y, all_predictions)

overall_f1 = f1_score(
    y,
    all_predictions,
    labels=categories,
    average="macro"
)

print("\nOVERALL RESULTS")
print("----------------")
print(f"Accuracy: {overall_accuracy:.4f}")
print(f"Macro F1: {overall_f1:.4f}")

print("\nCLASSIFICATION REPORT")
print("---------------------")

report = classification_report(
    y,
    all_predictions,
    labels=categories,
    zero_division=0
)

print(report)

# Save classification report
report_dict = classification_report(
    y,
    all_predictions,
    labels=categories,
    output_dict=True,
    zero_division=0
)

pd.DataFrame(report_dict).transpose().to_csv(
    RESULTS_DIR / "yamnet_svm_classification_report.csv"
)

# Save fold results
pd.DataFrame(fold_results).to_csv(
    RESULTS_DIR / "yamnet_svm_fold_results.csv",
    index=False
)

# Save confusion matrix
cm = confusion_matrix(
    y,
    all_predictions,
    labels=categories
)

cm_df = pd.DataFrame(
    cm,
    index=categories,
    columns=categories
)

cm_df.to_csv(
    CONFUSION_DIR / "yamnet_svm_confusion_matrix.csv"
)

# Save individual predictions
predictions_df = pd.DataFrame({
    "filename": filenames,
    "actual": y,
    "predicted": all_predictions,
    "fold": folds
})

predictions_df.to_csv(
    RESULTS_DIR / "yamnet_svm_predictions.csv",
    index=False
)

print("\nFILES SAVED")
print("-----------")
print("Classification report")
print("Fold results")
print("Predictions")
print("Confusion matrix")

print("\nSVM EVALUATION COMPLETE!")
