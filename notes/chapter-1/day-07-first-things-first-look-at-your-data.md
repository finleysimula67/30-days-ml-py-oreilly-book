# Day 7 - First Things First: Look at Your Data

**Date:** 18 December 2026  
**Reading:** Chapter 1, "First Things First: Look at Your Data" (pp. 19-20)  
**Status:** Completed

## 1. Why inspect data before building a model?

Before training a machine-learning model, first inspect the dataset and understand what its values represent. This helps identify the structure of the data, the meaning of each feature, and whether the values look reasonable for the task.

The Iris dataset contains numerical measurements. A raw NumPy array stores these values, but its columns do not automatically display the feature names. Converting the training features into a pandas DataFrame makes the data easier to read because the columns can be labelled with the feature names.

## 2. Important concepts

- **Data inspection:** Examining the dataset before modelling so that its structure and values are understood.
- **Data conversion:** Representing an existing dataset in a more useful format for inspection or analysis. Conversion should preserve the underlying observations and their meaning.
- **DataFrame:** A two-dimensional pandas structure with labelled rows and columns.
- **Feature names:** The descriptions of the input measurements. For Iris, these are sepal length, sepal width, petal length, and petal width.
- **Training data:** The portion used to fit the model. It is the data being inspected in this part of the Iris workflow.

## 3. The main idea in the Iris example

The training feature array can be represented as a DataFrame with the Iris feature names as its column labels. The general pattern is:

```python
import pandas as pd

iris_dataframe = pd.DataFrame(
    X_train,
    columns=iris_dataset.feature_names
)
```

This example shows the conversion pattern. Keep it only if it matches the code you used in your `data-conversion/` exercise; the exact script and output were not included in the session details supplied for this note.

Once represented as a DataFrame, the data is easier to inspect by column and sample. Visual inspection can also help reveal how measurements vary and whether some features appear to separate the flower groups.

## 4. Why this step matters

- It is easier to understand the data when columns have meaningful names.
- It helps catch misunderstandings about which measurement belongs to each column.
- It encourages checking the data before choosing or fitting a model.
- It provides a clearer view of the training samples without changing the underlying measurements.

## 5. What I learned

I studied the "First Things First: Look at Your Data" part of Chapter 1 and the data-conversion step. I learned that understanding and inspecting the data is an important part of the machine-learning workflow, not something to skip before modelling.

## 6. Key takeaway

A model can only learn from the data it receives. Before training it, understand the samples, feature columns, and values. Converting numerical arrays into a labelled DataFrame can make this inspection clearer.

## 7. Next step

Build the first classifier with the k-nearest neighbors algorithm, use it to predict a flower species, and then evaluate its performance on the held-out test data.
