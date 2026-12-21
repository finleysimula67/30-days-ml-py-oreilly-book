# ML with Python - Learning Journey

A practical 30-day learning journey based on *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido.

This repository documents my learning through Python experiments, practical exercises, notes, and small machine-learning projects. The goal is to understand the concepts, explore the tools, and apply what I learn through implementation rather than simply reproduce the textbook.

## Learning Objectives

- Understand the fundamentals of machine learning and its applications.
- Learn how to identify machine-learning tasks and understand the data required to solve them.
- Practise Python libraries used in data science and machine learning.
- Understand datasets, samples, features, and target labels.
- Learn how to inspect, convert, and prepare data for machine-learning tasks.
- Understand training data, test data, and model evaluation.
- Build classification models using scikit-learn.
- Understand supervised-learning tasks, model generalization, overfitting, and underfitting.
- Explore classification and regression datasets.
- Maintain practical notes and code examples throughout the learning journey.

## Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical computing and array operations |
| SciPy | Scientific and technical computing |
| pandas | Data manipulation and analysis |
| Matplotlib | Data visualisation |
| IPython | Interactive Python environment |
| Jupyter Notebook | Interactive coding and experimentation |
| scikit-learn | Machine-learning algorithms and utilities |

## Repository Structure

```text
.
├── .github/
├── .gitignore
├── README.md
├── requirements.txt
├── test_ml_packages.py
├── my_first_plot.png
│
├── data-conversion/
│   └── main.py
│
├── First-Model/
│   └── k-Nearest-Neighbors-model/
│       ├── architecture/
│       │   └── KNN Iris Classification Infographic.png
│       ├── Evaluating-model/
│       │   └── evaluate.py
│       └── train-model/
│           └── main.py
│
├── sample/
│   └── breast_cancer.py
│
├── libraries/
│   ├── 1-numpy/
│   ├── 2-scipy/
│   ├── 3-numpy & scipy/
│   ├── 4-space-representation/
│   ├── 5-matplotlib/
│   ├── 6-pandas/
│   └── 7-scikit-learn/
│       └── main.py
│
├── notebooks/
│
├── notes/
│   ├── README.md
│   ├── chapter-1/
│   │   ├── chapter-01-summary-and-outlook.md
│   │   ├── day-01-introduction-to-machine-learning.md
│   │   ├── day-02-task-data-and-python-ecosystem.md
│   │   ├── day-03-jupyter-and-library-practice.md
│   │   ├── day-04-pandas-and-python-environment.md
│   │   ├── day-05-exploring-the-iris-dataset.md
│   │   ├── day-06-training-and-test-data.md
│   │   ├── day-07-first-things-first-look-at-your-data.md
│   │   └── day-08-building-your-first-model-knn.md
│   │
│   └── chapter-2/
│       ├── day-09-supervised-learning-classification-regression-generalization.md
│       └── day-10-exploring-sample-datasets.md
│
└── Projects/
    └── FirstProject-Iris-Species-Detection/
        └── main.py
```

The repository structure reflects the current organisation of the learning exercises and projects. Update the tree whenever files or folders are renamed, added, or removed.

## Environment Setup

This project uses a Python virtual environment to keep dependencies isolated from other Python installations.

### Windows PowerShell

Activate the existing virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
python -m pip install -r requirements.txt
python -m pip check
```

Verify the active Python interpreter:

```powershell
python -c "import sys; print(sys.executable)"
python --version
```

Run the package verification script:

```powershell
python test_ml_packages.py
```

### Creating a New Virtual Environment

If the virtual environment has not been created yet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Always activate `.venv` before installing or using the project's dependencies. Packages installed in a different Python environment are not automatically available inside this virtual environment.

## Learning Documentation

The `notes/` directory contains Markdown files documenting concepts, explanations, practical exercises, observations, and questions from the learning journey.

The notes are organised by book chapter to make revision and reference easier.

### Chapter 1: Introduction to Machine Learning

This chapter covers:

- Machine-learning fundamentals and problem understanding.
- The relationship between machine learning, statistics, and artificial intelligence.
- The Python data science ecosystem.
- Data handling and exploration with pandas.
- Understanding samples, features, and target labels.
- Preparing training and test datasets.
- Building and evaluating an introductory K-Nearest Neighbors classifier.

A consolidated summary and outlook are available in:

`notes/chapter-1/chapter-01-summary-and-outlook.md`

### Chapter 2: Supervised Learning

This chapter introduces:

- Classification and regression.
- Binary and multiclass classification.
- Generalization to unseen data.
- Overfitting and underfitting.
- Model complexity and dataset size.
- Exploring sample datasets available through scikit-learn.

The daily notes document the concepts and practical exercises covered during the chapter.

## Practical Work: Iris Classification

The Iris dataset is used as an introductory example to understand the supervised machine-learning workflow.

### 1. Dataset Exploration

Load the Iris dataset using scikit-learn and inspect its description, feature names, species names, measurement values, and target labels.

The exercise introduces the relationship between samples, features, and target values.

### 2. Data Conversion and Inspection

Practise arranging the dataset in a readable, structured format for easier inspection and understanding.

Related exercise:

`data-conversion/main.py`

### 3. Training and Test Data Preparation

Use `train_test_split()` from `sklearn.model_selection` to divide the feature data and corresponding labels into training and test sets.

With the default 25% test size, the 150-sample Iris dataset produces:

- Training data: 112 samples with four features.
- Test data: 38 samples with four features.

Related exercise:

`libraries/7-scikit-learn/main.py`

### 4. Building a Classification Model

Use the K-Nearest Neighbors algorithm through `KNeighborsClassifier()`.

The initial experiment uses:

```python
knn = KNeighborsClassifier(n_neighbors=1)
```

The model is trained using `fit()` with the training features and labels.

Related exercise:

`First-Model/k-Nearest-Neighbors-model/train-model/main.py`

### 5. Making Predictions

Use `predict()` to classify a new flower based on its four measurements.

The predicted numerical label can be converted into a readable species name using the dataset's `target_names`.

### 6. Evaluating Model Performance

Evaluate the classifier using the held-out test data.

```python
y_pred = knn.predict(X_test)
```

Compare the predicted labels with the actual labels:

```python
np.mean(y_pred == y_test)
```

Alternatively, use:

```python
knn.score(X_test, y_test)
```

Both approaches calculate classification accuracy on the supplied test data.

Related exercise:

`First-Model/k-Nearest-Neighbors-model/Evaluating-model/evaluate.py`

The current KNN experiment uses one nearest neighbor as an introductory example. Its performance is not evidence that this setting is optimal for every classification problem.

## Exploring Sample Datasets

As part of Chapter 2, I started exploring sample datasets provided by scikit-learn to understand different types of supervised-learning problems.

The practical exercise uses two datasets.

### 1. Breast Cancer Wisconsin Dataset

Loaded using `load_breast_cancer()` from `sklearn.datasets`.

Dataset characteristics:

- 569 samples.
- 30 numerical features per sample.
- Two target classes: malignant and benign.
- 212 malignant samples.
- 357 benign samples.

This dataset demonstrates a binary classification problem, where the objective is to predict a category using the input measurements.

### 2. California Housing Dataset

Loaded using `fetch_california_housing()` from `sklearn.datasets`.

Dataset characteristics:

- 20,640 samples.
- Eight numerical input features.
- One continuous numerical target per sample.
- The target represents median house value in units of $100,000.

The input features describe income, housing characteristics, population, and geographical location.

This dataset demonstrates a regression problem, where the objective is to predict a numerical quantity.

Related exercise:

`sample/breast_cancer.py`

The purpose of this exercise is to understand dataset structures, feature names, target values, and class distributions before applying machine-learning algorithms.

Both datasets have been loaded and inspected. Model training and evaluation on these datasets are separate exercises for future learning.

## Current Learning Focus: Supervised Learning

Chapter 2 introduces supervised learning and the concepts needed to understand different machine-learning algorithms.

### Classification

Classification predicts a category or class label from a predefined set of possible outcomes.

- Binary classification has two possible classes, commonly called positive and negative.
- Multiclass classification has more than two possible classes.

### Regression

Regression predicts a numerical quantity, such as an estimated income or house value.

### Generalization

Generalization is a model's ability to make useful predictions on new, previously unseen data.

### Overfitting and Underfitting

- **Overfitting:** A model learns training-specific details or noise and performs worse on unseen data.
- **Underfitting:** A model is too simple to capture important patterns and performs poorly even on its training data.

### Model Complexity and Dataset Size

Model complexity needs to be considered in relation to the amount and quality of available training data.

More diverse and representative examples can help support more complex models. Repeating the same or nearly identical examples does not provide the same new information as collecting varied examples.

The current Chapter 2 work focuses on understanding these theoretical concepts and exploring sample datasets before moving into further algorithm implementations.

## Project Guidelines

- Keep `.venv/` out of version control. It is a local Python environment and should be excluded through `.gitignore`.
- Never commit passwords, API keys, access tokens, or sensitive `.env` files.
- Do not upload scanned textbook pages or redistribute copyrighted book content.
- Write learning notes in my own words and cite the book as the learning source.
- Commit useful code examples, diagrams, and generated visualisations created during the project.
- Keep code, study notes, and larger practical projects organised in their respective directories.

## Reference

Müller, Andreas C., and Sarah Guido. *Introduction to Machine Learning with Python: A Guide for Data Scientists*. O'Reilly Media.