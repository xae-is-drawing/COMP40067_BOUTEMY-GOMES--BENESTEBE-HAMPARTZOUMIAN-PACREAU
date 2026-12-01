from sklearn.neighbors import KNeighborsClassifier
from class_list import *
# country_names -> ["Austria", "Argentina", "Antigua and Barbuda", ...] (139 strings)
# country_classes -> ["Developped", "Developped", "Almost developped", ...] (139 strings)


def knn_function(k=14):
    """Creates and trains a KNN model with the specified number of neighbors (k)."""
    knn_model = KNeighborsClassifier(n_neighbors=k)
    knn_model.fit(train_set, tags)
    return knn_model


def predict_country_class(model, point):
    """Predicts the class of a country given its feature vector using the provided KNN model."""
    return model.predict([point])


model = knn_function(k=14)

"""
# Test program
for country in test_set:
    prediction = predict_country_class(model, data_by_country[country])
    print(f"{country}: {prediction[0]}")"""