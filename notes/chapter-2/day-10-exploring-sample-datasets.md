## Exploring Sample Datasets

As part of Chapter 2, I started exploring sample datasets available through scikit-learn to understand different types of supervised-learning problems.

The exercise uses two datasets:

### Breast Cancer Wisconsin Dataset

Loaded using `load_breast_cancer()` from `sklearn.datasets`.

- 569 samples.
- 30 numerical features per sample.
- Two target classes: malignant and benign.
- Class distribution: 212 malignant and 357 benign.

This dataset demonstrates a binary classification problem, where the objective is to predict a category from the input measurements.

### California Housing Dataset

Loaded using `fetch_california_housing()` from `sklearn.datasets`.

- 20,640 samples.
- Eight numerical input features.
- A continuous numerical target representing median house value.

The input features describe income, housing characteristics, population, and geographical location.

This dataset demonstrates a regression problem, where the objective is to predict a numerical quantity.

The practical exercise is located in:

`sample/breast_cancer.py`

The purpose of this exercise is to understand dataset structures, feature names, target values, and class distributions before applying machine-learning algorithms.

Both datasets have been loaded and inspected; model training and evaluation are separate future exercises.