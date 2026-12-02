from sklearn import svm
import matplotlib.pyplot as plt
import numpy as np
from class_list import *

#C is a regularization term balancing margin maximization and misclassification penalties. A higher C value forces stricter penalty for misclassifications.
def svm_function(c=None):
    """Creates and trains an SVM model with the specified regularization parameter C."""
    if c==None:
        svm_model = svm.SVC()
        svm_model.fit(train_set, tags)
        return svm_model
    else:
        svm_model= svm.SVC(C=c)
        svm_model.fit(train_set, tags)
        return svm_model


def predict_country_class_svm(model, point):
    """Predicts the class of a country given its feature vector using the provided SVM model."""
    return model.predict([point])

model=svm_function(0.79)


"""
for country in test_set:
    prediction=predict_country_class_svm(model, data_by_country[country])
    print(country, ":", prediction[0])

"""

