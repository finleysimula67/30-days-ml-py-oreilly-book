# ML with Python - Learning Journey

A practical 30-day learning journey based on *Introduction to Machine Learning with Python: A Guide for Data Scientists* by Andreas C. Müller and Sarah Guido.
s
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
│   ├── day-01-introduction-to-machine-learning.md
│   ├── day-02-task-data-and-python-ecosystem.md
│   ├── day-03-jupyter-and-library-practice.md
│   ├── day-04-pandas-and-python-environment.md
│   ├── day-05-exploring-the-iris-dataset.md
│   ├── day-06-training-and-test-data.md
│   ├── day-07-first-things-first-look-at-your-data.md
│   ├── day-08-building-your-first-model-knn.md
│   ├── day-09-supervised-learning-classification-regression-generalization.md
│   └── chapter-01-summary-and-outlook.md
│
└── Projects/
    └── FirstProject-Iris-Species-Detection/
        └── main.py
```

The tree reflects the project structure recorded during the learning journey. Keep it consistent with the actual filenames and folders in the repository as the project changes.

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

If the virtual environment has not been created yet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Always activate `.venv` before installing or using the project's dependencies. Packages installed in a different Python environment are not automatically available inside this virtual environment.

## Learning Documentation

The `notes/` directory contains separate Markdown files documenting concepts, explanations, practical exercises, observations, and questions from the learning journey.

The notes cover:

- Machine-learning fundamentals and problem understanding.
- Python libraries and the data science ecosystem.
- Data handling and exploration with pandas.
- Understanding samples, features, and target labels.
- Training and test data preparation.
- Building and evaluating a K-Nearest Neighbors classifier.
- Supervised learning, classification, regression, generalization, overfitting, and underfitting.
- Consolidated chapter summaries and future learning directions.

The numbered daily notes are individual study records. The README provides an overview of the project rather than a day-by-day progress checklist.

## Practical Work: Iris Classification

The Iris dataset is used as an introductory example to understand the supervised machine-learning workflow.

### 1. Dataset Exploration

Load the Iris dataset using scikit-learn and inspect its description, feature names, species names, measurement values, and target labels.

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

Use `predict()` to classify a new flower based on its four measurements. The predicted numerical label can be converted into a readable species name using the dataset's `target_names`.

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

## Current Learning Focus: Supervised Learning

Chapter 2 introduces supervised learning and the ideas needed to understand different algorithms.

### Classification

Classification predicts a category or class label from a set of possible outcomes. Binary classification has two classes, often called positive and negative. Multiclass classification has more than two possible classes.

### Regression

Regression predicts a numerical quantity, such as an estimated value on a continuous scale.

### Generalization

Generalization is a model's ability to make useful predictions on new, previously unseen data.

### Overfitting and Underfitting

- **Overfitting:** A model learns training-specific details or noise and performs worse on unseen data.
- **Underfitting:** A model is too simple to capture important patterns and performs poorly even on its training data.

### Model Complexity and Data Size

Model complexity needs to be considered in relation to the amount and quality of the available training data. More diverse, representative examples can help support more complex models. Repeating the same or nearly identical examples does not provide the same new information as collecting varied examples.

The current Chapter 2 work is theory-focused. No new code was written for these topics in the latest study session.

## Chapter 1 - Key Takeaways

Chapter 1 introduced the foundations of a machine-learning workflow, from understanding a problem and its data to preparing a dataset, training a model, making predictions, and evaluating performance.

The Iris classification exercise connected these concepts through a practical example. A consolidated summary and outlook are documented in:

`notes/chapter-01-summary-and-outlook.md`

## Project Guidelines

- Keep `.venv/` out of version control. It is a local Python environment and should be excluded through `.gitignore`.
- Never commit passwords, API keys, access tokens, or sensitive `.env` files.
- Do not upload scanned textbook pages or redistribute copyrighted book content. Write learning notes in your own words and cite the book as the learning source.
- Commit useful code examples, diagrams, and generated visualisations created during the project.
- Keep code, study notes, and larger practical projects organised in their respective directories.

## Reference

Müller, Andreas C., and Sarah Guido. *Introduction to Machine Learning with Python: A Guide for Data Scientists*. O'Reilly Media.
