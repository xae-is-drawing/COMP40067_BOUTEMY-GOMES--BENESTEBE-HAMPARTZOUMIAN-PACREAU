from sklearn.neighbors import KNeighborsClassifier
from class_list import *
# country_names -> ["Austria", "Argentina", "Antigua and Barbuda", ...] (139 strings)
# country_classes -> ["Developped", "Developped", "Almost developped", ...] (139 strings)


def knn_function(k=14):
    """Train and return a k-nearest-neighbors classifier using the training data."""
    knn_model = KNeighborsClassifier(n_neighbors=k)
    knn_model.fit(train_set, tags)
    return knn_model


def predict_country_class(point,k):
    """Train a classifier with k neighbors and predict the class for a data point."""
    # point -> [0.02, 8.11, 38.48, ...] (list of 24 floats)
    return knn_function(k).predict([point])


def predict_country_class(model, point):
    """Predict the class for a data point using an already-trained classifier."""
    return model.predict([point])


model = knn_function(k=14)
# Test program
for country in test_set:
    prediction = predict_country_class(model, data_by_country[country])
    print(f"{country}: {prediction[0]}")