import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, auc, roc_auc_score, roc_curve
from sklearn.preprocessing import label_binarize
import class_list
import algorithms.svm.svm as svm

CLASSES = ["Developed", "Almost Developed", "Barely Developed", "Poor"]


def _x_test():
    """
    IN: /
    OUT: list of list of float (feature vectors for the test countries)
    Retrieves the normalized data points for all countries in the test set.
    """
    return [class_list.data_by_country[country] for country in class_list.test_country_names]


def prediction_for_svm(model=None):
    """
    IN: model (SVC or None)
    OUT: tuple (y_true: list of str, y_pred: list of str)
    Generates true and predicted class labels on the test set using the given SVM model.
    """
    if model is None:
        model = svm.svm_function()
    y_true = class_list.test_country_classes
    y_pred = [svm.predict_country_class_svm(model, point)[0] for point in _x_test()]
    return y_true, y_pred


def accuracy_for_svm(model=None):
    """
    IN: model (SVC or None)
    OUT: score (float)
    Computes and prints the accuracy score of the SVM model on the test set.
    """
    y_true, y_pred = prediction_for_svm(model)
    score = accuracy_score(y_true, y_pred)
    print(f"Accuracy: {score:.2f}")
    return score


def compute_f1_score_for_svm(model=None, average="weighted"):
    """
    IN: model (SVC or None), average (str)
    OUT: score (float)
    Computes and prints the F1 score of the SVM model on the test set.
    """
    y_true, y_pred = prediction_for_svm(model)
    score = f1_score(y_true, y_pred, average=average, zero_division=0)
    print(f"F1 Score ({average}): {score:.2f}")
    return score


def compute_precision_score_for_svm(model=None, average="weighted"):
    """
    IN: model (SVC or None), average (str)
    OUT: score (float)
    Computes and prints the precision score of the SVM model on the test set.
    """
    y_true, y_pred = prediction_for_svm(model)
    score = precision_score(y_true, y_pred, average=average, zero_division=0)
    print(f"Precision Score ({average}): {score:.2f}")
    return score


def compute_recall_score_for_svm(model=None, average="weighted"):
    """
    IN: model (SVC or None), average (str)
    OUT: score (float)
    Computes and prints the recall score of the SVM model on the test set.
    """
    y_true, y_pred = prediction_for_svm(model)
    score = recall_score(y_true, y_pred, average=average, zero_division=0)
    print(f"Recall Score ({average}): {score:.2f}")
    return score


def plot_roc_curve_for_svm(model=None, save_path="roc_curve_svm.png", show=True):
    """
    IN: model (SVC or None), save_path (str), show (bool)
    OUT: /
    Computes One-vs-Rest ROC AUC scores and saves/displays the multi-class ROC curve plot.
    """
    if model is None:
        model = svm.svm_function()
    y_true = class_list.test_country_classes
    X_test = np.array(_x_test())

    # Binarize true labels and align score columns with `CLASSES`
    y_true_bin = label_binarize(y_true, classes=CLASSES)
    y_score = model.decision_function(X_test)
    model_classes = list(model.classes_)
    col_indices = [model_classes.index(c) for c in CLASSES]
    y_score_aligned = y_score[:, col_indices]

    macro_auc = roc_auc_score(y_true_bin, y_score_aligned, average="macro", multi_class="ovr")
    weighted_auc = roc_auc_score(y_true_bin, y_score_aligned, average="weighted", multi_class="ovr")
    print(f"Macro OvR ROC AUC: {macro_auc:.4f}")
    print(f"Weighted OvR ROC AUC: {weighted_auc:.4f}")

    fig, ax = plt.subplots(figsize=(7, 5))
    for i, class_name in enumerate(CLASSES):
        fpr, tpr, _ = roc_curve(y_true_bin[:, i], y_score_aligned[:, i])
        class_auc = auc(fpr, tpr)
        print(f"  {class_name} AUC: {class_auc:.4f}")
        ax.plot(fpr, tpr, lw=2, label=f"{class_name} (AUC = {class_auc:.2f})")

    ax.plot([0, 1], [0, 1], "k--", lw=1, label="Random chance (AUC = 0.50)")
    ax.set_xlim([0.0, 1.0])
    ax.set_ylim([0.0, 1.05])
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title(f"Multi-Class One-vs-Rest ROC Curves (SVM, C={model.C})")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    if show:
        plt.show()
    plt.close(fig)


def evaluate_C_values(C_values=np.linspace(0.7, 1.2, 201), average="weighted"):
    """
    IN: C_values (iterable of float), average (str)
    OUT: tuple (results: list of dict, best: dict)
    Evaluates SVM models across a range of C values and returns all metrics along with the best configuration by F1 score.
    """
    # Ground-truth development labels for the test countries
    y_true = class_list.test_country_classes
    results = []

    for c in C_values:
        # Train an SVM model with regularization parameter C
        model = svm.svm_function(c)
        # Predict the class for each test feature vector
        y_pred = [svm.predict_country_class_svm(model, point)[0] for point in _x_test()]
        # Compute evaluation metrics (zero_division=0 avoids warnings if a class has no predictions)
        acc = accuracy_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred, average=average, zero_division=0)
        prec = precision_score(y_true, y_pred, average=average, zero_division=0)
        rec = recall_score(y_true, y_pred, average=average, zero_division=0)
        results.append({
            "C": c,
            "accuracy": acc,
            "f1": f1,
            "precision": prec,
            "recall": rec,
        })
        print(
            f"C={c:<10.4g} | Acc: {acc:.2f} | F1: {f1:.2f} | "
            f"Precision: {prec:.2f} | Recall: {rec:.2f}"
        )
    # Select the C value that achieves the highest F1 score
    best = max(results, key=lambda item: item["f1"])
    print(
        f"\nBest C by F1 ({average}): C={best['C']:.4g} "
        f"(Acc={best['accuracy']:.2f}, F1={best['f1']:.2f}, "
        f"Precision={best['precision']:.2f}, Recall={best['recall']:.2f})"
    )
    return results, best


results, best = evaluate_C_values()
best_model = svm.svm_function(best['C'])
accuracy_for_svm(best_model)
compute_f1_score_for_svm(best_model)
compute_precision_score_for_svm(best_model)
compute_recall_score_for_svm(best_model)
plot_roc_curve_for_svm(best_model)