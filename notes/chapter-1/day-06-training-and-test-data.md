# Day 6 — Measuring Success: Training and Test Data

- **Date completed:** 17 December 2026
- **Completion time:** 18:36 (Nepal time)
- **Reading section:** Measuring Success — Training and Testing Data
- **Page range:** Add the exact page number(s) from my copy of the book; they were not recorded in the study log.
- **Status:** Done
- **Project:** Iris dataset — splitting data for training and testing
- **Code:** `libraries/7-scikit-learn/main.py`

## What I studied

I studied why a dataset should be divided into separate training and test sets before evaluating a machine-learning model. The training set is used to teach the model patterns from examples. The test set is held aside so that, after training, I can check how well the model performs on samples it did not use during training.

I also learned the naming convention commonly used in scikit-learn examples: `X` represents the input features, while `y` represents the target labels. For the Iris dataset, `X` contains the four flower measurements and `y` contains the corresponding species labels.

## Key concepts

### Training set

The **training set** contains input features (`X_train`) and their correct target labels (`y_train`). A model uses these paired examples during training to learn a relationship between the measurements and the target category.

### Test set

The **test set** contains separate input features (`X_test`) and their correct labels (`y_test`). It is kept out of model training. After the model has been trained, its predictions can be compared with `y_test` to evaluate how well it works on data it did not train on.

The test set is not simply a way to check whether the Python program runs. It is used to estimate how well the trained model may perform on previously unseen examples.

### Feature matrix `X` and target vector `y`

- **`X` (uppercase):** The feature matrix. Each row represents one sample, and each column represents one feature. For Iris, the four columns are sepal length, sepal width, petal length, and petal width.
- **`y` (lowercase):** The one-dimensional target array. It contains the correct species label for each sample in the same row order as its corresponding feature record.

The uppercase `X` and lowercase `y` are conventions, not special Python keywords. Python variable names are case-sensitive.

### `train_test_split()`

`train_test_split()` is a utility from `sklearn.model_selection`. It divides input arrays into training and test portions. When it receives both the feature data and target labels, it splits them together so each feature row remains matched with its correct label.

In this example, the function uses its default settings:

- `test_size` defaults to `0.25`, so 25% of the samples are assigned to the test set.
- The remaining samples are used for training (approximately 75%).
- `shuffle` defaults to `True`, so the samples are shuffled before splitting.
- `random_state=0` makes the shuffle and resulting split reproducible when the same data and software behaviour are used again.

## Code practice — splitting the Iris dataset

```python
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

iris_dataset = load_iris()

X_train, X_test, y_train, y_test = train_test_split(
    iris_dataset['data'],
    iris_dataset['target'],
    random_state=0
)

print("X_train Shape: {}".format(X_train.shape))
print("Y_train Shape: {}".format(y_train.shape))

print("X_test Shape: {}".format(X_test.shape))
print("Y_test Shape: {}".format(y_test.shape))
```

## Explanation of the code

1. `from sklearn.model_selection import train_test_split` imports the function that divides arrays into training and test sets.
2. `from sklearn.datasets import load_iris` imports the function used to load scikit-learn's built-in Iris dataset.
3. `iris_dataset = load_iris()` loads the dataset. The feature measurements are available through `iris_dataset['data']`, and the correct species labels are available through `iris_dataset['target']`.
4. `train_test_split(...)` receives both arrays. It returns four outputs in this order: training features, test features, training labels, and test labels.
5. `X_train` stores the feature rows used for training. `X_test` stores the held-out feature rows used for testing.
6. `y_train` stores the labels that match `X_train`. `y_test` stores the labels that match `X_test`.
7. `random_state=0` controls the random shuffling so the same split can be reproduced. It does not mean that the dataset has zero randomness or that the split is always the best possible split.
8. `.shape` reports an array's dimensions. For a feature matrix, the first number is the number of samples and the second is the number of features. For a one-dimensional target array, the shape contains only the number of labels.
9. The strings `"Y_train Shape"` and `"Y_test Shape"` are just printed labels. The actual Python variables are lowercase `y_train` and `y_test`; Python distinguishes uppercase and lowercase names.

## Output and interpretation

```text
X_train Shape: (112, 4)
Y_train Shape: (112,)
X_test Shape: (38, 4)
Y_test Shape: (38,)
```

The standard Iris dataset has 150 samples and 4 features per sample.

| Array | Shape | Meaning |
|---|---:|---|
| `X_train` | `(112, 4)` | 112 training samples, each with 4 features |
| `y_train` | `(112,)` | 112 training labels, one for each training sample |
| `X_test` | `(38, 4)` | 38 test samples, each with 4 features |
| `y_test` | `(38,)` | 38 test labels, one for each test sample |

The test portion is 25% of 150, which is 37.5. Because the number of samples must be a whole number, scikit-learn rounds the test-set count up to 38; the remaining 112 samples go into the training set. Therefore, the output is consistent with the default 25% test split.

The matching sample and label counts are important: every feature row in `X_train` has a corresponding label in `y_train`, and every row in `X_test` has a corresponding label in `y_test`.

## What I learned

- A model should be trained on one part of the available labelled data and evaluated on a separate part.
- The training set is used to learn; the test set is held out for evaluation after training.
- In common scikit-learn notation, `X` represents input features and `y` represents target labels.
- `train_test_split()` can split features and labels together while keeping their correspondence.
- With the default settings, `train_test_split()` uses 25% of the samples for testing and shuffles before splitting.
- `random_state=0` makes the split reproducible.
- The Iris split produced 112 training samples and 38 test samples, with four features per sample.

## Important distinction — what this code has and has not done

This program has **prepared the data split**. It has not trained a classifier, generated predictions, or calculated an accuracy score yet. Those require a model and additional steps, such as fitting the model with `X_train` and `y_train`, then evaluating predictions against `y_test`.

The test set should remain separate from model training. Repeatedly using test results to make modelling choices can make the final evaluation less reliable; a validation set or cross-validation is commonly used when tuning a model.

## Next step

Continue with the book's Iris example and learn how to choose and train a classifier using the training data, then evaluate it using the held-out test data.
