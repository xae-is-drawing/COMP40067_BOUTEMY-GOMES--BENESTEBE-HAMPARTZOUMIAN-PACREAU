from sklearn.tree import DecisionTreeClassifier
from class_list import *

tree_model = DecisionTreeClassifier(max_depth=3, random_state=64)
#random_state controls the randomness of the estimator. The features are always randomly permuted at each split. To obtain a deterministic behaviour during fitting, random_state has to be fixed to an integer.
tree_model.fit(train_set, tags)

def predict_country_class_tree(point):
    return tree_model.predict([point])

#test
for country in test_set:
    prediction=predict_country_class_tree(data_by_country[country])
    print(country, ":", prediction[0])

def tree_function(max_depth):
    tree_model = DecisionTreeClassifier(max_depth=max_depth, random_state=64)
    tree_model.fit(train_set, tags)
    return tree_model
    


