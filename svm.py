from sklearn import svm
import matplotlib.pyplot as plt
import numpy as np
from class_list import *


svm_model = svm.SVC()
svm_model.fit(train_set, tags)

def predict_country_class_svm(point):
    return svm_model.predict([point])

for country in test_set:
    prediction=predict_country_class_svm(data_by_country[country])
    print(country, ":", prediction[0])

