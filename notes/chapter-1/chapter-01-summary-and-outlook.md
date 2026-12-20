# Chapter 1 - Introduction to Machine Learning with Python: Summary and Outlook

**Book:** *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido  
**Chapter:** 1 - Introduction  
**Learning project:** 30 Days Challenge

## 1. What machine learning is

Machine learning uses data to learn patterns that can support predictions or decisions. Instead of writing a separate rule for every possible situation, we provide examples and use an algorithm to learn a relationship from them. The learned model can then make predictions for new inputs.

This chapter uses a supervised-learning example: predicting the species of an Iris flower from its measured features.

## 2. Start with the task and the data

Before selecting an algorithm, understand the problem and the dataset:

- What question should the model answer?
- What does one sample represent?
- Which columns are the input features?
- What is the target the model should predict?
- Is the data suitable for answering the question?
- How will performance be checked?

A model cannot compensate for a poorly defined task or unsuitable data.

## 3. Python tools used in the learning workflow

- **NumPy:** Arrays and numerical operations.
- **SciPy:** Scientific and technical computing tools.
- **pandas:** Structured data handling, especially tables and DataFrames.
- **Matplotlib:** Data visualisation and plots.
- **IPython and Jupyter:** Interactive Python work with code, output, and explanations.
- **scikit-learn:** Machine-learning datasets, model algorithms, data splitting, prediction, and evaluation tools.

Each library has a different role. They are commonly used together in a Python data-science workflow.

## 4. The Iris dataset: features, samples, and targets

The Iris dataset contains 150 flower samples. Each sample has four numerical measurements:

1. Sepal length
2. Sepal width
3. Petal length
4. Petal width

The target is the flower species. In the scikit-learn dataset, target values are numerical labels that correspond to the names in `target_names`.

- **Sample:** One flower's record.
- **Feature:** One measured property used as input.
- **Target/label:** The correct species class associated with a sample.

For this task, the four measurements form `X`, and the species labels form `y`.

## 5. The basic supervised-learning workflow

The Iris exercise demonstrates this sequence:

1. **Load the data:** Obtain the feature measurements and labels.
2. **Inspect the data:** Check its description, feature names, target names, dimensions, values, and representation.
3. **Prepare the data:** Keep features and their matching labels together. Convert data to a clearer representation, such as a labelled pandas DataFrame, when useful for inspection.
4. **Split the data:** Use `train_test_split()` to create training and test sets.
5. **Choose a model:** Create a classifier such as `KNeighborsClassifier`.
6. **Fit the model:** Call `fit(X_train, y_train)` so the model can use the training examples and labels.
7. **Predict:** Call `predict()` on new feature data.
8. **Evaluate:** Compare test predictions with the true test labels or use the classifier's `score()` method.

## 6. Training data and test data

The training set is used to fit the model. The test set is held back and used to estimate how well the model predicts samples it did not train on.

In the current Iris split, the 150 samples are divided into 112 training samples and 38 test samples. Each feature row remains paired with its corresponding target label.

The test score is useful, but it is an estimate for this particular split. It does not guarantee the same performance on every future dataset.

## 7. First model: k-nearest neighbors

The k-nearest neighbors (KNN) classifier predicts the class of a new sample by looking at nearby examples in the training set.

In the project code:

```python
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X_train, y_train)
```

With `n_neighbors=1`, the prediction uses the label of the single nearest training example. The model can then predict a new flower:

```python
prediction = knn.predict(X_new)
```

The input must contain four features in the same order as the training data. A single sample is still represented as a two-dimensional array with shape `(1, 4)`.

## 8. Measuring model performance

After predicting labels for the test set:

```python
y_pred = knn.predict(X_test)
```

Accuracy is the fraction of test labels predicted correctly:

```python
np.mean(y_pred == y_test)
```

For a scikit-learn classifier, this is equivalent to:

```python
knn.score(X_test, y_test)
```

Both compare the model's predictions with the known test labels.

## 9. Important practical lessons

- Understand the task and data before choosing an algorithm.
- Keep features and labels correctly paired.
- Inspect data rather than treating arrays as unexplained numbers.
- Keep test data separate from model fitting.
- Match the order and meaning of features when predicting new samples.
- Understand what a score measures before judging a model.
- A simple working example is a starting point, not proof that a model is ready for real-world use.

## 10. What this chapter has not established

This first Iris example introduces the workflow; it does not prove that one model is best for every classification problem. A single train/test split and one accuracy score do not fully describe robustness, fairness, performance on future data, or suitability for deployment. KNN also relies on distances between feature values, so differences in feature scales can matter. These are important ideas to investigate as the learning journey continues.

## 11. Chapter 1 summary

Chapter 1 connects the main stages of a basic machine-learning task. It begins with understanding the problem and data, introduces the Python libraries used to work with data, and then uses the Iris dataset to demonstrate supervised classification. The data is inspected and divided into training and test sets. A KNN classifier is fitted on the training set, used to predict a flower species, and evaluated on held-out test samples.

The central lesson is that machine learning is not just choosing an algorithm. It is a complete process involving a clear task, suitable data, careful preparation, model training, prediction, and honest evaluation.

## 12. Outlook

The next stage of learning is to build on this first workflow rather than memorise the Iris example. Continue by understanding how different algorithms learn, how model settings affect results, how to compare models fairly, and how to avoid overestimating performance. Keep recording what each experiment changes, what metric is used, and what the result actually supports.

**My chapter checkpoint:** I can explain the difference between features and targets, training and test sets, fitting and predicting, and prediction and evaluation. I have run a first KNN classification example on the Iris dataset.
