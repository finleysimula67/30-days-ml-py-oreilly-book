from sklearn.datasets import load_breast_cancer
from sklearn.datasets import fetch_california_housing
import numpy as np

# Breast Cancer Dataset
cancer = load_breast_cancer()

print("Breast Cancer Dataset")
print("X.shape: {}".format(cancer.data.shape))
print("y.shape: {}".format(cancer.target.shape))

print("Sample counts per class: {}".format(
    {n: v for n, v in zip(
        cancer.target_names,
        np.bincount(cancer.target)
    )}
))

print("Feature names: {}".format(cancer.feature_names))


# California Housing Dataset
housing = fetch_california_housing()

X = housing.data
y = housing.target

print("\nCalifornia Housing Dataset")
print("X.shape: {}".format(X.shape))
print("y.shape: {}".format(y.shape))
print("Feature names: {}".format(housing.feature_names))