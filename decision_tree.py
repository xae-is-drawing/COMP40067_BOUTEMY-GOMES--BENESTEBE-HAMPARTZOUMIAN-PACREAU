from sklearn.tree import DecisionTreeClassifier
from class_list import *


def tree_function(max_depth=3):
    tree_model = DecisionTreeClassifier(max_depth=max_depth, random_state=64)
    tree_model.fit(train_set, tags)
    return tree_model


def predict_country_class(model, point):
    return model.predict([point])


model = tree_function(max_depth=3)

# Test program
for country in test_set:
    prediction = predict_country_class(model, data_by_country[country])
    print(f"{country}: {prediction[0]}")