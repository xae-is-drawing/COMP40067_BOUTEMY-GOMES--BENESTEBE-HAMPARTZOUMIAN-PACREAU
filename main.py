from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

import random
import class_list
import knn
import decision_tree
import svm


def choose_model():
    """Lets you pick and train one of the 3 models."""
    print("\nChoose a model:")
    print("1. KNN")
    print("2. Decision Tree")
    print("3. SVM")
    choice = input("Your choice (1/2/3): ").strip()

    if choice == "1":
        k = input("Value of k (default = 14): ").strip()
        k = int(k) if k.isdigit() else 14
        return f"KNN (k={k})", knn.knn_function(k)

    elif choice == "2":
        depth = input("Value of max_depth (default = 3): ").strip()
        depth = int(depth) if depth.isdigit() else 3
        return f"Decision Tree (max_depth={depth})", decision_tree.tree_function(depth)

    elif choice == "3":
        c = input("Value of C (default = 0.79): ").strip()
        try:
            c = float(c) if c else 0.79
        except ValueError:
            c = 0.79
        return f"SVM (C={c})", svm.svm_function(c)

    else:
        print("Invalid choice, defaulting to KNN (k=14).")
        return "KNN (k=14)", knn.knn_function(14)


def test_single_country():
    """Tests a single country with the chosen model."""
    name = input("\nExact name of the country to test: ").strip()

    if name not in class_list.data_by_country:
        print(f"Country '{name}' not found.")
        return

    model_name, model = choose_model()
    features = class_list.data_by_country[name]
    prediction = model.predict([features])[0]

    print(f"\nPrediction for '{name}' using {model_name}: {prediction}")


def evaluate_models():
    """Computes accuracy, precision, recall, and F1-score for each model on the test set."""
    y_true = class_list.test_country_classes
    X_test = [class_list.data_by_country[c] for c in class_list.test_country_names]

    models = {
        "KNN (k=14)": knn.knn_function(14),
        "Decision Tree (max_depth=3)": decision_tree.tree_function(3),
        "SVM (C=0.79)": svm.svm_function(0.79),
    }

    print("\n--- Model Performance on Test Set ---")
    for name, model in models.items():
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_true, y_pred)
        prec = precision_score(y_true, y_pred, average="weighted", zero_division=0)
        rec = recall_score(y_true, y_pred, average="weighted", zero_division=0)
        f1 = f1_score(y_true, y_pred, average="weighted", zero_division=0)

        print(f"\n{name}:")
        print(f"  Accuracy  : {acc:.2f}")
        print(f"  Precision : {prec:.2f}")
        print(f"  Recall    : {rec:.2f}")
        print(f"  F1-Score  : {f1:.2f}")


def main():
    while True:
        print("\n================ MENU ================")
        print("1. Test a country with a model")
        print("2. Compute accuracy and metrics for all models")
        print("3. Quit")
        choice = input("Choice: ").strip()

        if choice == "1":
            test_single_country()
        elif choice == "2":
            evaluate_models()
        elif choice == "3":
            print(random.choice([
                "Goodbye!", "Au revoir!", "Adios!", "Sayonara!", "Ciao!",
                "Auf Wiedersehen!", "Adeus!", "Búcsú!", "Selamat tinggal!",
                "Zàijiàn!", "Annyeonghi gaseyo!", "Iilaa Alliqa!"
            ]))
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()