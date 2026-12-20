# Day 5 — Exploring the Iris dataset

- **Date completed:** 16 December 2026
- **Reading scope:** pp. 13–16
- **Status:** Done
- **Project:** Initial Iris dataset exploration

## What I studied

I started exploring the Iris dataset provided by scikit-learn. The purpose of this exercise was to understand the structure of a dataset before using it for a machine-learning task. I inspected its available keys, description, species names, feature names, data type, dimensions, first few samples, and target values.

## Code practice — loading and inspecting the dataset

```python
from sklearn.datasets import load_iris

# IN - 1: Load the Iris dataset
iris_dataset = load_iris()
print("Keys of iris-dataset: \n{}".format(iris_dataset.keys()))

# IN - 2: Display the beginning of the dataset description
print(iris_dataset['DESCR'][:193] + "\n....")

# IN - 3: Display the class/species names
print("Target names: {}".format(iris_dataset['target_names']))

# IN - 4: Display the input feature names
print("Feature names: {}".format(iris_dataset['feature_names']))

# IN - 5: Check the type of the feature data
print("Types of data: {}".format(type(iris_dataset['data'])))

# IN - 6: Check the shape of the feature data
print("Shape of data: {}".format(iris_dataset['data'].shape))

# IN - 7: Display the first five samples
print("First five samples:\n{}".format(iris_dataset['data'][:5]))

# IN - 8: Check the type of the target labels
print("Type of target: {}".format(type(iris_dataset['target'])))

# IN - 9: Check the shape of the target labels
print("Shape of target: {}".format(iris_dataset['target'].shape))

# IN - 10: Display the target labels
print("Target:\n{}".format(iris_dataset['target']))
```

## Explanation of each part

1. `from sklearn.datasets import load_iris` imports the function that loads the Iris example dataset from scikit-learn.
2. `load_iris()` loads the dataset. The returned object is dictionary-like, so its information can be accessed using keys such as `'data'`, `'target'`, and `'feature_names'`.
3. `iris_dataset.keys()` lists the keys available in the returned dataset object. This is a useful first step because it shows what information can be inspected.
4. `iris_dataset['DESCR']` contains a textual description of the dataset. `[:193]` selects only the first 193 characters so the output stays short.
5. `iris_dataset['target_names']` contains the names of the flower species that the target labels represent.
6. `iris_dataset['feature_names']` contains the names of the measured input columns. For Iris, these describe sepal length, sepal width, petal length, and petal width, measured in centimetres.
7. `type(iris_dataset['data'])` checks the Python type of the feature data. It is a NumPy array in this dataset.
8. `iris_dataset['data'].shape` reports the dimensions of the feature matrix. The standard Iris dataset has 150 samples and 4 feature columns, so its shape is `(150, 4)`.
9. `iris_dataset['data'][:5]` selects the first five rows (five flower samples), including all four measurements for each sample. It does **not** select the first five columns. The original print label saying “first five columns” should therefore be changed to “first five samples” or “first five rows.”
10. `type(iris_dataset['target'])` checks the type of the target-label array. It is also a NumPy array.
11. `iris_dataset['target'].shape` reports the number of target labels. Its shape is `(150,)`, meaning there is one target label for each of the 150 samples.
12. `iris_dataset['target']` displays the numerical class labels. In this dataset, the class codes correspond by position to `target_names`: 0 to the first species name, 1 to the second, and 2 to the third.

## Understanding the dataset terms

- **Sample:** One individual flower record. In this dataset, one row in `data` represents one flower.
- **Feature:** An input measurement used to describe a sample. The four Iris features are sepal length, sepal width, petal length, and petal width.
- **Feature matrix (`data`):** The collection of all samples and their input measurements. Here it has 150 rows and 4 columns.
- **Target / label:** The correct category associated with a sample. Here it identifies the Iris species and is represented by a numerical class code.
- **Target names:** The readable species names associated with the numerical target codes.

A useful machine-learning distinction is that features are the information supplied to a model, while the target is the answer the model is intended to predict. In scikit-learn examples, the feature matrix is often named `X` and the target array is often named `y`.

## What I learned

- A dataset contains more than just its measurements; it also provides descriptions and names for its features and targets.
- The Iris dataset separates input measurements (`data`) from the correct class labels (`target`).
- The shape `(150, 4)` means 150 flower samples and 4 measured features per sample.
- The target array has one label for each sample.
- Inspecting data types, shapes, feature names, and target names helps me understand a dataset before training a model.

## Current project status

The current `main.py` exercise loads and explores the Iris dataset. It does not yet split the data into training and test sets, fit a machine-learning model, predict species, or evaluate accuracy. Those steps should be added only after studying the corresponding sections of the book.

The project is more accurately described as **Iris Species Classification** than “species detection,” because the intended task is to assign a flower to one of the known species categories using its measurements.

## Next step

Continue with the book's Iris example. Learn how samples, features, and target labels are used when preparing training and test data, before fitting a classifier.
