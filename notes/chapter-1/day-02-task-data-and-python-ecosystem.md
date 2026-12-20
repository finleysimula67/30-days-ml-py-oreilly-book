# Day 2 — Understanding the Task and Data; Python Ecosystem

**Date:** 13 December 2026  
**Status:** Completed  
**Reading scope:** Continuation of Chapter 1: “Knowing Your Task and Knowing Your Data,” “Why Python?”, and the introduction to scikit-learn and supporting libraries.

## 1. Knowing your task and knowing your data

Before selecting an ML algorithm, understand the relationship between the data you are working with and the task you want to solve. The book's questions help frame the problem before implementation.

### Questions to ask before solving an ML problem

1. **What question am I trying to answer?** Define the actual problem instead of starting with an algorithm.
2. **Can the dataset I have answer it?** Check whether the collected data contains information relevant to the question.
3. **How should I phrase the question as an ML problem?** Decide whether the task is a prediction, classification, regression, grouping, or another kind of problem.
4. **Have I collected enough representative data?** The data should cover the situations where the model is expected to work.
5. **Which features have I extracted?** Consider whether the available features contain useful information for making the required predictions.
6. **How will I measure success in my application?** Choose a measurable evaluation method connected to the actual goal.
7. **How will the ML solution interact with the other parts of my research or product?** A model is usually one part of a larger system, not the whole product.

**Main idea:** Understand the problem, data, features, and definition of success before choosing a model. A sophisticated algorithm cannot compensate for a poorly defined task or unsuitable data.

## 2. Why Python?

The three practical reasons extracted from the reading and notes:

- Python is a general-purpose programming language, so it can be used beyond machine learning.
- It allows interactive work with code through environments such as Jupyter Notebook.
- It supports quick iteration and convenient experimentation.

Python is the language used in this book's examples. I will use Python for these exercises rather than translating the examples into Rust, so that the programming language does not distract from learning the ML concepts.

## 3. What is scikit-learn?

scikit-learn is an open-source Python machine-learning library. It provides tools for common ML tasks such as data preparation, model training, prediction, and evaluation.

It sits alongside other libraries that serve different roles:

| Library / tool | Role |
| --- | --- |
| NumPy | Numerical arrays and mathematical operations |
| SciPy | Additional scientific and technical computing routines |
| pandas | Structured data and table-like DataFrames |
| Matplotlib | Charts and visualisation |
| IPython | Enhanced interactive Python shell |
| Jupyter Notebook | Notebook interface for combining code, output, and written explanations |
| scikit-learn | Machine-learning algorithms and utilities |

These tools complement one another; they are not all machine-learning algorithms.

## 4. NumPy and SciPy capabilities noted

The topics recorded during the reading include:

- Linear algebra operations.
- Fourier transforms.
- Pseudorandom number generation.

A useful API-level distinction to keep in mind while practising:

- NumPy provides array operations and modules such as `numpy.linalg`, `numpy.fft`, and `numpy.random`.
- SciPy builds on the NumPy ecosystem and provides broader scientific-computing functionality, including modules such as `scipy.linalg` and `scipy.fft`.

These are library capabilities to explore; the presence of a topic in the notes does not mean I have mastered its mathematics or API yet.

## 5. Installation record

The PowerShell command used was:

```powershell
python -m pip install numpy matplotlib ipython scikit-learn pandas
```

The installation output reported:

| Package | Version shown |
| --- | ---: |
| NumPy | 2.5.3 |
| Matplotlib | 3.11.2 |
| IPython | 9.19.1 |
| scikit-learn | 1.10.0 |
| pandas | 3.0.6 |
| SciPy | 1.18.1 (dependency downloaded for scikit-learn) |

The output showed that NumPy and pandas were already satisfied in the user-level Python installation, while the other required packages and dependencies were installed there. The package path shown was under the Python 3.13 user package directory.

I also reported installing / exploring Jupyter Notebook separately. The visible pip command above does not include the separate `notebook` package, so the environment should be checked before relying on it.

### PATH warning

PowerShell warned that `ipython.exe` and `pygmentize.exe` were installed in a Scripts directory that was not on PATH. This warning does not mean the Python imports failed. It only means Windows may not find those standalone commands by name. Running a module through the active interpreter, for example `python -m IPython`, is an alternative.

## Main takeaway

The task and data must guide the ML approach. Python makes it practical to experiment, while scikit-learn supplies ML tools and libraries such as NumPy, SciPy, pandas, and Matplotlib support numerical work, scientific computing, data handling, and visualisation.

## Recall questions

1. Why should the task and dataset be understood before an algorithm is selected?
2. What is the difference between a feature and a target?
3. What makes data representative of the problem?
4. Why is Python useful for interactive experimentation?
5. What is the role of scikit-learn compared with NumPy and pandas?
6. Which NumPy modules are associated with linear algebra, Fourier transforms, and random-number generation?
