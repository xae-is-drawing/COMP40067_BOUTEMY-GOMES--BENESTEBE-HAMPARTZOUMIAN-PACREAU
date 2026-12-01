from sklearn.neighbors import KNeighborsClassifier
from class_list import *
# country_names -> ["Austria", "Argentina", "Antigua and Barbuda", ...] (139 strings)
# country_classes -> ["Developped", "Developped", "Almost developped", ...] (139 strings)


def knn_function(k=14):
    knn_model = KNeighborsClassifier(n_neighbors=k)
    knn_model.fit(train_set, tags)
    return knn_model


def predict_country_class(model, point):
    return model.predict([point])


model = knn_function(k=14)
# Test program
for country in test_set:
    prediction = predict_country_class(model, data_by_country[country])
    print(f"{country}: {prediction[0]}")