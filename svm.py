from sklearn import svm
import matplotlib.pyplot as plt
import numpy as np
from class_list import *

#C is a regularization term balancing margin maximization and misclassification penalties. A higher C value forces stricter penalty for misclassifications.
def svm_function(c=None):
    if c==None:
        svm_model = svm.SVC()
        svm_model.fit(train_set, tags)
        return svm_model
    else:
        svm_model= svm.SVC(C=c)
        svm_model.fit(train_set, tags)
        return svm_model


def predict_country_class_svm(point, C=None):
    return svm_function(C).predict([point])

def predict_country_class_svm_model(model, point):
    return model.predict([point])

model=svm_function(1)

for country in test_set:
    prediction=predict_country_class_svm(model, data_by_country[country])
    print(country, ":", prediction[0])


