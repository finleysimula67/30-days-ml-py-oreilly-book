# Day 3 — Jupyter Notebook and Python Library Practice

**Date:** 14 December 2026  
**Status:** Study and coding practice recorded  
**Focus:** Explore the Jupyter Notebook environment and practise using NumPy, SciPy, and Matplotlib.

## 1. What I worked on

Today I moved from reading about the Python ecosystem to opening the tools and practising with code. I explored Jupyter Notebook and worked through small programs organised by library/topic.

The visible project structure at the end of the session showed:

| Location | What is recorded |
| --- | --- |
| `libraries/1-numpy/` | NumPy practice folder (the screenshot does not show a filename inside it) |
| `libraries/2-scipy/program2.py` | SciPy practice program |
| `libraries/3-numpy & scipy/program3.py` | Combined NumPy and SciPy practice program |
| `libraries/4-space-representation/program4.py` | Space-representation practice program |
| `libraries/5-matplotlib/program-5-sine.py` | Matplotlib sine example, based on the filename |
| `my_first_plot.png` | A generated plot image in the project root |
| `test_ml_packages.py` | A package test program in the project root |

This log records the file and folder names visible in the editor screenshot. The internal contents of the Python files were not supplied here, so I am not claiming details about operations that cannot be confirmed from their filenames.

## 2. What each library is for

### NumPy

NumPy is used for numerical computing with arrays. It provides efficient array operations and mathematical functionality. Topics to explore include array creation, indexing, vectorised calculations, and the modules for linear algebra, Fourier transforms, and pseudorandom numbers.

### SciPy

SciPy provides additional scientific and technical computing routines built around NumPy arrays. It is useful for more specialised numerical tasks. The exact functions practised should be recorded after reviewing the code in `program2.py` and `program3.py`.

### Matplotlib

Matplotlib is used to create visualisations from data. The project contains a sine-example script and a generated plot image. The important learning point is the connection between data values and a visual representation: values can be plotted so that a pattern or relationship becomes easier to inspect.

### Jupyter Notebook

Jupyter Notebook provides an interactive environment where code, output, and written explanations can live together. It is useful for experimentation because a learner can run code in small cells and inspect results without rerunning an entire script every time.

### IPython

IPython is an enhanced interactive Python shell and is also part of the ecosystem used by Jupyter. It is not the same thing as the Jupyter Notebook application.

## 3. Project organisation

The work is grouped under `libraries/` by topic. This is a reasonable approach for small experiments because each program can focus on one library or concept. Keep the handwritten explanations in the separate `notes/` directory and put actual `.ipynb` notebook files in a `notebooks/` directory if you begin saving notebooks.

A small naming improvement for later: `3-numpy & scipy` could eventually become `3-numpy-and-scipy` to make paths easier to type. Do not rename it while scripts or editor tabs depend on the current path; it is optional, not urgent.

## 4. Environment issue noticed during package testing

The root folder contains `test_ml_packages.py`. An earlier attempt to run a package test while the `.venv` environment was active produced:

```text
ModuleNotFoundError: No module named 'numpy'
```

The earlier installation log showed packages installed in the user-level Python 3.13 directory. The error occurred while the project virtual environment was active, which means the packages may have been installed in a different interpreter environment.

The correct next check is to install project dependencies while `.venv` is active, using the project's `requirements.txt`, then verify the imports and run the test script again. Do not delete `.venv` or install packages blindly into multiple Python environments.

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python test_ml_packages.py
```

The environment should be marked verified only after the script runs successfully. The screenshot confirms the test file exists, not that the test has passed.

## 5. What I learned today

- I started using the Python tools rather than only reading their descriptions.
- Jupyter Notebook supports interactive, cell-based experimentation.
- NumPy and SciPy support numerical and scientific computing.
- Matplotlib turns numerical values into visual plots.
- Organising experiments by library makes it easier to revisit code.
- Python packages must be installed in the same environment/interpreter that runs the program.

## Next session — Day 4

Continue with the planned introduction to pandas, scikit-learn, and the conventions used in the book. Also revisit the package-test error and verify that the dependencies are installed inside the project's `.venv`.

## Questions to answer after reviewing the code

1. Which NumPy operations did `program3.py` use?
2. Which specific SciPy module or function did `program2.py` use?
3. What data was passed to Matplotlib in `program-5-sine.py`?
4. What is the difference between running a `.py` script and a Jupyter notebook cell?
5. Does `test_ml_packages.py` pass when run from the project's `.venv`?
