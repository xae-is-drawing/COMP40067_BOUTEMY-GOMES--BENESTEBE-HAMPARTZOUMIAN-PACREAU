from sklearn.neighbors import KNeighborsClassifier
from class_list import *
# country_names -> ["Austria", "Argentina", "Antigua and Barbuda", ...] (139 strings)
# country_classes -> ["Developped", "Developped", "Almost developped", ...] (139 strings)





knn_model = KNeighborsClassifier(n_neighbors=3)
knn_model.fit(train_set, tags)


def predict_country_class(point):
    # point -> [0.02, 8.11, 38.48, ...] (list of 24 floats)
    return knn_model.predict([point])


# Test program
for country in test_set:
    prediction = predict_country_class(data_by_country[country])
    print(f"{country}: {prediction[0]}")
    # Output example -> "Canada: Developped"


def knn_function(k):
    knn_model = KNeighborsClassifier(n_neighbors=k)
    knn_model.fit(train_set, tags)
    return knn_model