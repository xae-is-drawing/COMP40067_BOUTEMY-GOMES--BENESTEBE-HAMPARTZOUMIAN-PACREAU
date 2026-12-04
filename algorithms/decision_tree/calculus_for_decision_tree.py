import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, auc, roc_auc_score, roc_curve
from sklearn.preprocessing import label_binarize
import class_list
import algorithms.decision_tree.decision_tree as decision_tree

CLASSES = ["Developed", "Almost Developed", "Barely Developed", "Poor"]


def _x_test():
    """
    IN: /
    OUT: list of list of float (feature vectors for the test countries)
    Extracts and returns the test feature vectors for each country in the test set.
    """
    return [class_list.data_by_country[country] for country in class_list.test_country_names]


def prediction_for_decision_tree(model=None):
    """
    IN: model: DecisionTreeClassifier (optional, defaults to None)
    OUT: tuple of list (y_true) and list of str (y_pred)
    Generates true and predicted class labels for the test dataset using the decision tree model.
    """
    if model is None:
        model = decision_tree.tree_function()
    y_true = class_list.test_country_classes
    y_pred = [decision_tree.predict_country_class(model, point)[0] for point in _x_test()]
    return y_true, y_pred


def accuracy_for_decision_tree(model=None):
    """
    IN: model: DecisionTreeClassifier (optional, defaults to None)
    OUT: float (accuracy score)
    Computes, prints, and returns the accuracy score of the decision tree model.
    """
    y_true, y_pred = prediction_for_decision_tree(model)
    score = accuracy_score(y_true, y_pred)
    print(f"Accuracy: {score:.2f}")
    return score


def compute_f1_score_for_decision_tree(model=None, average="weighted"):
    """
    IN: model: DecisionTreeClassifier (optional), average: str (default="weighted")
    OUT: float (F1 score)
    Computes, prints, and returns the F1 score of the decision tree model.
    """
    y_true, y_pred = prediction_for_decision_tree(model)
    score = f1_score(y_true, y_pred, average=average, zero_division=0)
    print(f"F1 Score ({average}): {score:.2f}")
    return score


def compute_precision_score_for_decision_tree(model=None, average="weighted"):
    """
    IN: model: DecisionTreeClassifier (optional), average: str (default="weighted")
    OUT: float (precision score)
    Computes, prints, and returns the precision score of the decision tree model.
    """
    y_true, y_pred = prediction_for_decision_tree(model)
    score = precision_score(y_true, y_pred, average=average, zero_division=0)
    print(f"Precision Score ({average}): {score:.2f}")
    return score


def compute_recall_score_for_decision_tree(model=None, average="weighted"):
    """
    IN: model: DecisionTreeClassifier (optional), average: str (default="weighted")
    OUT: float (recall score)
    Computes, prints, and returns the recall score of the decision tree model.
    """
    y_true, y_pred = prediction_for_decision_tree(model)
    score = recall_score(y_true, y_pred, average=average, zero_division=0)
    print(f"Recall Score ({average}): {score:.2f}")
    return score


def plot_roc_curve_for_decision_tree(model=None, save_path="roc_curve_decision_tree.png", show=True):
    """
    IN: model: DecisionTreeClassifier (optional), save_path: str, show: bool (default=True)
    OUT: None
    Computes multi-class One-vs-Rest ROC AUC scores, plots the ROC curves, saves the figure, and optionally displays it.
    """
    if model is None:
        model = decision_tree.tree_function()
    y_true = class_list.test_country_classes
    X_test = np.array(_x_test())

    # Binarize true labels and align score columns with `CLASSES`
    y_true_bin = label_binarize(y_true, classes=CLASSES)
    y_score = model.predict_proba(X_test)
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
    ax.set_title(f"Multi-Class One-vs-Rest ROC Curves (Decision Tree, max_depth={model.max_depth})")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    if show:
        plt.show()
    plt.close(fig)


def evaluate_max_depth_values(max_depth_values=range(1, 21), average="weighted"):
    """
    IN: max_depth_values: iterable (default=range(1, 21)), average: str (default="weighted")
    OUT: tuple (results: list of dicts, best: dict)
    Iterates through a range of max_depth values, evaluates performance metrics for each, and identifies the optimal depth.
    """
    y_true = class_list.test_country_classes
    results = []
    for max_depth in max_depth_values:
        model = decision_tree.tree_function(max_depth)
        y_pred = [decision_tree.predict_country_class(model, point)[0] for point in _x_test()]
        acc = accuracy_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred, average=average, zero_division=0)
        prec = precision_score(y_true, y_pred, average=average, zero_division=0)
        rec = recall_score(y_true, y_pred, average=average, zero_division=0)
        results.append({
            "max_depth": max_depth,
            "accuracy": acc,
            "f1": f1,
            "precision": prec,
            "recall": rec,
        })
        print(
            f"max_depth={max_depth:2d} | Acc: {acc:.2f} | F1: {f1:.2f} | "
            f"Precision: {prec:.2f} | Recall: {rec:.2f}"
        )
    # Select the max_depth value that achieves the highest F1 score
    best = max(results, key=lambda item: item["f1"])
    print(
        f"\nBest max_depth by F1 ({average}): max_depth={best['max_depth']} "
        f"(Acc={best['accuracy']:.2f}, F1={best['f1']:.2f}, "
        f"Precision={best['precision']:.2f}, Recall={best['recall']:.2f})"
    )
    return results, best


results, best = evaluate_max_depth_values()
best_model = decision_tree.tree_function(best['max_depth'])
accuracy_for_decision_tree(best_model)
compute_f1_score_for_decision_tree(best_model)
compute_precision_score_for_decision_tree(best_model)
compute_recall_score_for_decision_tree(best_model)
plot_roc_curve_for_decision_tree(best_model)