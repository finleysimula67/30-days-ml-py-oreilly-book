# Day 8 - Building Your First Model: k-Nearest Neighbors

**Date:** 19 December 2026  
**Reading:** Chapter 1, "Building Your First Model: k-Nearest Neighbors" (enter the exact printed page range from your book)  
**Status:** Completed

## 1. Goal of the session

Use the Iris training data to build a first classification model, make a prediction for a new flower, and evaluate the model using the separate test data.

## 2. Important concepts

- **Classification:** A supervised-learning task in which a model predicts a category or class. In this exercise, the categories are Iris species.
- **k-Nearest Neighbors (k-NN):** A classification method that compares a new sample with samples in the training data. It predicts a class using the labels of the nearest training samples.
- **Neighbor (`n_neighbors`):** The number of nearby training samples used to make a prediction. With `n_neighbors=1`, the class of the single nearest training sample is used.
- **Fit:** The `fit()` method gives the model the training features and their correct labels. For this KNN example, it stores the training examples for later neighbor comparisons.
- **Predict:** The `predict()` method produces a predicted class label for each supplied input sample.
- **Accuracy:** The proportion of test samples for which the predicted label matches the true label.

## 3. Code walkthrough - `main.py`

### Import the tools

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
```

- `load_iris()` loads the example dataset.
- `train_test_split()` divides the features and labels into training and test sets.
- `KNeighborsClassifier` provides the KNN classification model.
- NumPy (`np`) is used to create the new sample as an array.

### Load and separate inputs and labels

```python
iris_dataset = load_iris()
X = iris_dataset["data"]
y = iris_dataset["target"]
```

`X` contains the four measurements for each flower. `y` contains the matching species label. Uppercase `X` is commonly used for the feature matrix, while lowercase `y` is commonly used for the target vector.

### Split the dataset

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, random_state=0
)
```

The function shuffles and splits the data by default. With the default test proportion, 112 samples are used for training and 38 for testing. The features and labels are split together so each flower keeps its correct label.

`random_state=0` makes the random split reproducible when the same data and settings are used.

### Create and train the KNN model

```python
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X_train, y_train)
```

The model uses the single nearest training sample to classify a new flower. `fit()` supplies the training measurements and their known species labels. In this KNN implementation, the training examples are retained so their distances can be compared with a new sample.

### Prepare one new flower and predict its class

```python
X_new = np.array([[5, 2.9, 1, 0.2]])
print("X_new.shape: {}".format(X_new.shape))

prediction = knn.predict(X_new)
print("Prediction: {}".format(prediction))
print("Prediction target name: {}".format(
    iris_dataset["target_names"][prediction]
))
```

The new flower has four measurements in the same feature order used by the dataset: sepal length, sepal width, petal length, and petal width. The values must use the same units and order as the training features.

The shape is `(1, 4)`: one sample with four features. Even for one flower, scikit-learn expects a two-dimensional input where rows represent samples and columns represent features.

`predict()` returns a numerical class label. Indexing `target_names` with that label converts it into the corresponding species name.

## 4. Code walkthrough - `evaluate.py`

This file repeats the loading, splitting, model creation, and fitting steps so it can evaluate the trained model in a self-contained script. It then adds:

```python
y_pred = knn.predict(X_test)
print("Test set prediction:\n{}".format(y_pred))
```

This predicts a species label for every flower in the held-out test set.

```python
print("Test set score: {:.2f}".format(np.mean(y_pred == y_test)))
```

`y_pred == y_test` compares each predicted label with its correct label and produces Boolean results. `np.mean()` treats `True` as 1 and `False` as 0, so the mean is the fraction of predictions that were correct.

```python
print("Test set score: {:.2f}".format(knn.score(X_test, y_test)))
```

For a scikit-learn classifier, `score(X_test, y_test)` returns the mean accuracy on the supplied test set. It should match the value calculated with `np.mean(y_pred == y_test)` because both measure the proportion of correct predictions.

## 5. Important distinction: prediction vs evaluation

- `knn.predict(X_new)` predicts the class of one new flower.
- `knn.predict(X_test)` predicts classes for the held-out test samples.
- Comparing `y_pred` with `y_test`, or calling `knn.score()`, measures how well those test predictions match the known labels.

The test set is kept separate from fitting so it can provide an initial check on how the model performs on samples it did not train on.

## 6. What I practised

- Imported and used `KNeighborsClassifier`.
- Loaded the Iris dataset and separated features (`X`) from labels (`y`).
- Reused `train_test_split()` to prepare training and test data.
- Created a one-neighbor KNN classifier.
- Trained the classifier with `fit()`.
- Prepared a new flower with the expected two-dimensional shape.
- Used `predict()` to predict its species.
- Evaluated test predictions using both `np.mean(y_pred == y_test)` and `knn.score(X_test, y_test)`.

## 7. Key takeaway

I built my first supervised classification model with KNN. The exercise connected the earlier steps - loading data, identifying features and labels, and splitting the dataset - to model fitting, prediction, and evaluation.

## 8. Points to remember

- Keep the feature order consistent between training and new prediction data.
- Keep the test set separate from model fitting.
- `n_neighbors=1` means one nearest training example decides the predicted class; it does not mean one feature or one test sample.
- A test score is an estimate of performance on this particular split, not a guarantee that the model will perform equally well on every future dataset.

## 9. Next step

Review the Chapter 1 workflow and its limitations. Continue to the next chapter with a clear understanding of how a basic supervised-learning example moves from raw data to prediction and evaluation.
