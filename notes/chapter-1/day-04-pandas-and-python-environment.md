# Day 4 — pandas, scikit-learn, and the Python environment

- **Date completed:** 16 December 2026 (catch-up session)
- **Reading scope:** pp. 10–12
- **Status:** Done

## What I studied

I read the introductory material about pandas, scikit-learn, and the conventions used in the book. I also checked the Python and library versions available in my development environment so I could confirm which tools were installed for the exercises.

### pandas

pandas is a Python library for working with structured data. Its main table structure is a **DataFrame**, which stores data in rows and named columns. A DataFrame is useful when the information is naturally organised as a table, such as people and their names, locations, and ages.

### scikit-learn

scikit-learn is a Python machine-learning library. It provides tools for working with datasets and, later in the book, for preparing data, training models, making predictions, and evaluating results. In this session, I began using one of its built-in datasets in the Iris project; I have not trained a model yet.

### Checking the Python environment

I checked the Python version and the versions of the libraries used in the book. This matters because the commands need to run in the same Python environment where the packages were installed. In this project, that environment is `.venv`.

Useful checks:

```powershell
python --version
python -c "import sys; print(sys.executable)"
python -m pip list
```

The `sys.executable` command confirms the path of the active Python interpreter. When `.venv` is active, this path should point inside the project's `.venv` folder.

## Code practice — creating and displaying a pandas DataFrame

```python
import pandas as pd
from IPython.display import display

# Create a small dataset of people
data = {
    'Name': ["Nabin", "Peter", "Finley", "Beast"],
    'Location': ["Kathmandu", "Berlin", "Rolpa", "New York"],
    'Age': [18, 33, 25, 57]
}

data_pandas = pd.DataFrame(data)

display(data_pandas)

# Show only the rows where Age is greater than 30
display(data_pandas[data_pandas.Age > 30])
```

**Note:** In the actual script, remove the extra leading space before `data =` if it is present. Python indentation must be consistent. Also, the original location value `NewYork` can be written as `New York` for readability; this does not affect the filtering example.

### Explanation

1. `import pandas as pd` imports pandas and gives it the short alias `pd`, which is commonly used in Python examples.
2. `from IPython.display import display` imports `display()`, which presents objects such as DataFrames as formatted tables in a Jupyter Notebook.
3. `data` is a Python dictionary. Each key is a column name, and its value is a list of entries for that column.
4. All lists have four items, so pandas can place the values into four matching rows.
5. `pd.DataFrame(data)` converts the dictionary into a DataFrame. The result is stored in `data_pandas`.
6. `display(data_pandas)` displays the complete table.
7. `data_pandas.Age > 30` checks the Age column and creates a True/False result for each row.
8. `data_pandas[data_pandas.Age > 30]` uses that condition to select only rows where the age is greater than 30.
9. With the values in this example, the filtered table contains Peter (33) and Beast (57).

The final line is a **row filter** using a Boolean condition; it is not a database or SQL query. An equally clear column-access form is `data_pandas[data_pandas['Age'] > 30]`.

## What I learned

- A Python dictionary can be used as the starting point for a pandas DataFrame.
- A DataFrame organises related values into named columns and rows.
- `display()` is useful for viewing DataFrames neatly in a Jupyter Notebook.
- A Boolean condition can filter a DataFrame to show only the rows that match it.
- Checking the active Python interpreter helps avoid installing packages into one environment and running code in another.

## Questions / points to revisit

- Practise selecting a single column and filtering with more than one condition.
- Record the exact Python and library version numbers returned by my own environment rather than copying version numbers from another machine.
- Review the book's scikit-learn naming conventions as they appear in the upcoming examples. A common convention is `X` for the feature matrix and `y` for the target labels.

## Next step

Continue with the Iris dataset and identify what one sample, the feature columns, and the target labels represent.
