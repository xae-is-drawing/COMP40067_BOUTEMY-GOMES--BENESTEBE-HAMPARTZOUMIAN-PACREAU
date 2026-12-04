# Introduction to Machine Learning

Project for `INTRODUCTION TO MACHINE LEARNING`.

Goal: classify the countries of the [Countries of the World 2023](<https://www.kaggle.com/datasets/nelgiriyewithana/countries-of-the-world-2023>) dataset (Kaggle) into four classes (`Developed`, `Almost Developed`, `Barely Developed`, `Poor`) using three models: KNN, Decision Tree and SVM.

---

## Architecture

The project is coded in Python, and mainly uses [pandas](<https://pandas.pydata.org/docs/>), [scikit-learn](<https://scikit-learn.org/stable/>), [matplotlib](<https://matplotlib.org/stable/>) and [seaborn](<https://seaborn.pydata.org/>).

Here is its file tree:
```
COMP40067_BOUTEMY-GOMES--BENESTEBE-HAMPARTZOUMIAN-PACREAU
├── README.md
├── main.py
├── class_list.py
├── data_creator.py
├── data_visualization.py
├── summary_statistics.py
├── algorithms
│   ├── decision_tree
│   │   ├── decision_tree.py
│   │   └── calculus_for_decision_tree.py
│   ├── knn
│   │   ├── knn.py
│   │   └── calculus_for_knn.py
│   └── svm
│       ├── svm.py
│       └── calculus_for_svm.py
└── data
    ├── world-data-2023.csv
    ├── cleaned-world-data.csv (genereted by data_creator.py)
    ├── cleared-world-data.csv (genereted by data_creator.py)
    ├── normalized-world-data.csv (genereted by data_creator.py)
    ├── knn_developed.csv
    ├── knn_poor.csv
    ├── decision_tree_developed.csv
    ├── decision_tree_poor.csv
    ├── svm_developed.csv
    └── svm_poor.csv
```

---

## How to run

> **Always `cd` into the project root before running anything.**
> The files read `data/...` and import `class_list` / `algorithms.*` relatively to the folder you are in. Running a script from another folder (or from inside `algorithms/`) will crash with a `FileNotFoundError` or a `ModuleNotFoundError`.

Install the dependencies:

```
pip install pandas numpy scikit-learn matplotlib seaborn
```

Then, from the project root:

```
python main.py
```

The scripts inside `algorithms/` must be run **as modules** from the project root (dots instead of slashes, no `.py`):

```
python -m algorithms.svm.calculus_for_svm
```

and **not** with `python algorithms/svm/calculus_for_svm.py`.
