import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, auc, roc_auc_score, roc_curve
from sklearn.preprocessing import label_binarize
import class_list
import algorithms.knn.knn as knn


def prediction_for_knn():
    """
    IN: /
    OUT: tuple (y_true: list of str, y_pred: list of str)
    Generates true and predicted class labels on the test set using the KNN model.
    """
    y_true = class_list.test_country_classes
    y_pred = [
        knn.predict_country_class(class_list.data_by_country[country])[0]
        for country in class_list.test_country_names
    ]
    return y_true, y_pred


def accuracy_for_knn():
    """
    IN: /
    OUT: /
    Computes and prints the accuracy score of the KNN model on the test set.
    """
    y_true, y_pred = prediction_for_knn()
    score = accuracy_score(y_true, y_pred)
    print(f"Accuracy: {score:.2f}")


def compute_f1_score_for_knn(average="weighted", show_per_class=False):
    """
    IN: average (str), show_per_class (bool)
    OUT: score (float)
    Computes and prints the F1 score of the KNN model on the test set.
    """
    y_true, y_pred = prediction_for_knn()
    score = f1_score(y_true, y_pred, average=average, zero_division=0)
    print(f"F1 Score ({average}): {score:.2f}")
    return score


def compute_precision_score_for_knn(average="weighted", show_per_class=False):
    """
    IN: average (str), show_per_class (bool)
    OUT: score (float)
    Computes and prints the precision score of the KNN model on the test set.
    """
    y_true, y_pred = prediction_for_knn()
    score = precision_score(y_true, y_pred, average=average, zero_division=0)
    print(f"Precision Score ({average}): {score:.2f}")
    return score


def compute_recall_score_for_knn(average="weighted", show_per_class=False):
    """
    IN: average (str), show_per_class (bool)
    OUT: score (float)
    Computes and prints the recall score of the KNN model on the test set.
    """
    y_true, y_pred = prediction_for_knn()
    score = recall_score(y_true, y_pred, average=average, zero_division=0)
    print(f"Recall Score ({average}): {score:.2f}")
    return score


def plot_roc_curve_for_knn(save_path="roc_curve.png"):
    """
    IN: save_path (str)
    OUT: /
    Computes One-vs-Rest ROC AUC scores for KNN and saves/displays the multi-class ROC curve plot.
    """
    classes = ["Developed", "Almost Developed", "Barely Developed", "Poor"]
    y_true = class_list.test_country_classes
    X_test = np.array([
        class_list.data_by_country[country]
        for country in class_list.test_country_names
    ])

    # Binarize true labels and align probability columns with `classes`
    y_true_bin = label_binarize(y_true, classes=classes)
    y_score = knn.knn_model.predict_proba(X_test)
    model_classes = list(knn.knn_model.classes_)
    col_indices = [model_classes.index(c) for c in classes]
    y_score_aligned = y_score[:, col_indices]

    macro_auc = roc_auc_score(y_true_bin, y_score_aligned, average="macro", multi_class="ovr")
    weighted_auc = roc_auc_score(y_true_bin, y_score_aligned, average="weighted", multi_class="ovr")
    print(f"Macro OvR ROC AUC: {macro_auc:.4f}")
    print(f"Weighted OvR ROC AUC: {weighted_auc:.4f}")

    fig, ax = plt.subplots(figsize=(7, 5))
    for i, class_name in enumerate(classes):
        fpr, tpr, _ = roc_curve(y_true_bin[:, i], y_score_aligned[:, i])
        class_auc = auc(fpr, tpr)
        print(f"  {class_name} AUC: {class_auc:.4f}")
        ax.plot(fpr, tpr, lw=2, label=f"{class_name} (AUC = {class_auc:.2f})")

    ax.plot([0, 1], [0, 1], "k--", lw=1, label="Random chance (AUC = 0.50)")
    ax.set_xlim([0.0, 1.0])
    ax.set_ylim([0.0, 1.05])
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("Multi-Class One-vs-Rest ROC Curves (KNN, k=3)")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.show()


#accuracy_for_knn()
#compute_f1_score_for_knn()
#compute_precision_score_for_knn()
#compute_recall_score_for_knn()
#plot_roc_curve_for_knn()

def evaluate_k_values(k_values=range(1, 130), average="weighted"):
    """
    IN: k_values (iterable of int), average (str)
    OUT: results (list of dict)
    Evaluates KNN models across a range of k values and prints the best k configuration by F1 score.
    """
    y_true = class_list.test_country_classes
    results = []
    for k in k_values:
        model = knn.knn_function(k)
        # Generate predicted class labels aligned with test_country_names
        y_pred = [
            knn.predict_country_class(model, class_list.data_by_country[country])[0]
            for country in class_list.test_country_names
        ]
        # Compute evaluation metrics (zero_division=0 avoids warnings when a class has no predictions)
        acc = accuracy_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred, average=average, zero_division=0)
        prec = precision_score(y_true, y_pred, average=average, zero_division=0)
        rec = recall_score(y_true, y_pred, average=average, zero_division=0)
        # Store all metrics for this k value
        results.append({
            "k": k,
            "accuracy": acc,
            "f1": f1,
            "precision": prec,
            "recall": rec,
        })
        print(
            f"k={k:2d} | Acc: {acc:.2f} | F1: {f1:.2f} | "
            f"Precision: {prec:.2f} | Recall: {rec:.2f}"
        )   
    # Select the k value that achieves the highest F1 score
    best = max(results, key=lambda item: item["f1"])
    print(
        f"\nBest k by F1 ({average}): k={best['k']} "
        f"(Acc={best['accuracy']:.2f}, F1={best['f1']:.2f}, "
        f"Precision={best['precision']:.2f}, Recall={best['recall']:.2f})"
    )
    return results


evaluate_k_values(range(1, 130))