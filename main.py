from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

import csv
import random
import class_list
import algorithms.knn.knn as knn
import algorithms.decision_tree.decision_tree as decision_tree
import algorithms.svm.svm as svm


def choose_model():
    """Lets you pick and train one of the 3 models."""
    print("\nChoose a model:")
    print("1. KNN")
    print("2. Decision Tree")
    print("3. SVM")
    choice = input("Your choice (1/2/3): ").strip()

    if choice == "1":
        k = input("Value of k (default = 14): ").strip()
        if k.isdigit() and int(k) > 0:
            k = int(k)
        else:
            k = 14
        return f"KNN (k={k})", knn.knn_function(k)

    elif choice == "2":
        depth = input("Value of max_depth (default = 3): ").strip()
        if depth.isdigit() and int(depth) > 0:
            depth = int(depth)
        else:
            depth = 3
        return f"Decision Tree (max_depth={depth})", decision_tree.tree_function(depth)

    elif choice == "3":
        c = input("Value of C (default = 0.79): ").strip()
        if c.replace(".", "", 1).isdigit() and float(c) > 0:
            c = float(c)
        else:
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



def test_all_countries_and_analyze():
    """Tests all countries with a chosen model, exports CSVs only for Developed and Poor, and displays top/bottom 3 features."""
    model_name, model = choose_model()
    # Clean model prefix for filenames: "KNN (k=14)" -> "knn", "Decision Tree (...)" -> "decision_tree"
    model_prefix = model_name.split("(")[0].strip().lower().replace(" ", "_")

    # Read normalized-world-data.csv to keep column names and rows aligned
    with open("data/normalized-world-data.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        feature_cols = [col for col in fieldnames if col != "Country"]
        rows = list(reader)

    # Group rows by predicted class (only keeping Developed and Poor)
    grouped_rows = {
        "Developed": [],
        "Poor": []
    }

    for row in rows:
        country = row["Country"]
        features = class_list.data_by_country[country]
        pred = model.predict([features])[0]
        if pred in grouped_rows:
            grouped_rows[pred].append(row)


    # Create CSV only for Developed and Poor (e.g., knn_developed.csv, knn_poor.csv)
    print(f"\n--- Generating CSV files for {model_name} ---")
    for class_label, class_rows in grouped_rows.items():
        class_slug = class_label.lower().replace(" ", "_")
        filename = f"data/{model_prefix}_{class_slug}.csv"
        with open(filename, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(class_rows)
        print(f"Created {filename} ({len(class_rows)} countries)")
    # Helper to compute and print top 3 highest and lowest column averages (we define this function inside test_all_countries_and_analyze to access grouped_rows and feature_cols)
    def print_feature_extremes(target_class, label_fr):
        class_rows = grouped_rows[target_class]
        if not class_rows:
            print(f"\nNo countries predicted as '{target_class}'.")
            return
        averages = {}
        for col in feature_cols:
            vals = [float(r[col]) for r in class_rows]
            averages[col] = sum(vals) / len(vals)

        sorted_features = sorted(averages.items(), key=lambda x: x[1], reverse=True)
        top_3 = sorted_features[:3]
        bottom_3 = sorted_features[-3:]
        print(f"\n=== {label_fr} ({target_class} - {len(class_rows)} countries) ===")
        print("Top 3 highest average features:")
        for feat, avg in top_3:
            print(f"  + {feat}: {avg:.2f}")

        print("Top 3 lowest average features:")
        for feat, avg in reversed(bottom_3):
            print(f"  - {feat}: {avg:.2f}")


    print_feature_extremes("Developed", "Developed Countries")
    print_feature_extremes("Poor", "Poor Countries")


def main():
    while True:
        print("\n================ MENU ================")
        print("1. Test a country with a model")
        print("2. Compute accuracy and metrics for all models")
        print("3. Analysis on all countries")
        print("4. Quit")
        choice = input("Choice: ").strip()
        if choice == "1":
            test_single_country()
        elif choice == "2":
            evaluate_models()
        elif choice == "3":
            test_all_countries_and_analyze()
        elif choice == "4":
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