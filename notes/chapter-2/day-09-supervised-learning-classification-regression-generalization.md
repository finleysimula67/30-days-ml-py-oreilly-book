# Supervised Learning: Classification, Regression and Model Generalization

**Date:** 20 December 2026
**Learning day:** 9
**Reading:** Chapter 2 - Supervised Learning, pp. 25–29
**Status:** Completed
**Practical work:** Theory and reading only; no new code was written today.

## 1. What I studied

Today I began Chapter 2, *Supervised Learning*. I read about the two main types of supervised-learning tasks, how a model should perform on unseen data, and the relationship between model complexity and the amount of training data available.

A supervised-learning system is trained using examples that contain both input information and the correct output. Preparing a useful training set requires human work, especially when examples must be collected, checked, and labelled. After training, the model can use what it learned to make predictions for new inputs. The predictions still need to be evaluated using suitable data and metrics; a model does not automatically judge its own performance.

## 2. Supervised learning

**Supervised learning** is a machine-learning approach in which a model learns from labelled training examples. Each example contains:

- **Features (`X`):** the input information or measurements given to the model.
- **Target (`y`):** the correct output or label associated with those inputs.

The model learns a relationship between the features and the target, then uses that relationship to predict outputs for new examples.

## 3. Classification

**Classification** is a supervised-learning task in which the model predicts a class or category from a set of possible labels.

Examples:

- Predicting whether an email is spam or not spam.
- Identifying the species of an Iris flower.

### Binary classification

**Binary classification** has two possible classes. These are commonly described as the **positive class** and the **negative class**. For example, a spam classifier may label an email as spam (positive) or not spam (negative).

The positive and negative labels depend on how the problem is defined; they do not automatically mean good and bad.

### Multiclass classification

**Multiclass classification** has more than two possible classes. Predicting one of the three Iris species is an example.

## 4. Regression

**Regression** is a supervised-learning task in which the model predicts a numerical value representing a quantity. The output is generally treated as continuous rather than as a category.

For example, a model might estimate a person's annual income using information such as their education and other relevant features.

## 5. Classification versus regression

The main difference is the kind of target the model is asked to predict:

| Classification | Regression |
|---|---|
| Predicts a class or category. | Predicts a numerical quantity. |
| Output comes from a set of labels. | Output represents a value on a numerical scale. |
| Example: spam or not spam. | Example: estimated annual income. |

The distinction is about the prediction task and target, not simply whether a computer happens to display a number. A classification model may internally use numbers to represent class labels, but its task is still to choose a category.

## 6. Generalization

**Generalization** is a model's ability to make useful predictions on new, previously unseen data, rather than only performing well on the examples it was trained on.

A model is not useful merely because it memorizes its training examples. It should learn patterns that also apply to new examples drawn from the problem it is intended to solve.

The test set provides one way to estimate how well a trained model generalizes. It must remain separate from the data used to train the model.

## 7. Overfitting

**Overfitting** happens when a model is too complex for the amount or quality of training data available and learns details or noise that do not represent general patterns.

Typical sign:

- The model performs very well on its training data.
- Its performance is noticeably worse on unseen test data.

An overfitted model has learned the training examples too specifically and does not generalize well.

## 8. Underfitting

**Underfitting** happens when a model is too simple to capture the important patterns in the data.

Typical sign:

- The model performs poorly on the training data.
- It also performs poorly on unseen test data.

An underfitted model has not learned enough of the relationship between the features and the target.

## 9. Model complexity and dataset size

Model complexity should be considered in relation to the amount and quality of available training data.

- A highly complex model can fit many details in a dataset, including noise, and may overfit when there are too few representative examples.
- A simpler model may be more appropriate when only a limited amount of data is available, although a model that is too simple can underfit.
- A larger and more representative dataset can support learning more complex patterns because the model has more useful examples from which to learn.
- Adding duplicates or many nearly identical examples does not provide the same benefit as collecting genuinely new, varied, representative data.

More data does not guarantee a better model by itself. The quality, diversity, relevance, and correct labelling of the data also matter.

## 10. Questions this chapter is beginning to answer

The supervised-learning chapter will help explain:

1. How supervised-learning algorithms learn from labelled data.
2. How they make predictions for new examples.
3. How model complexity affects their behaviour and generalization.
4. What model parameters and user-selected options control.
5. How different supervised-learning algorithms can be applied to different tasks.

## 11. Key takeaways

- Supervised learning uses labelled examples containing features and known targets.
- Classification predicts categories; regression predicts numerical quantities.
- Generalization means performing well on new, unseen examples.
- Overfitting means learning training-specific details that do not generalize.
- Underfitting means the model is too simple to learn the important patterns.
- Model complexity must be considered alongside the amount and quality of representative training data.
- Collecting more duplicate or nearly identical examples does not add as much useful information as collecting diverse, relevant examples.
- Human effort is needed to prepare and label useful training data. A trained model can then automate predictions, but its performance still needs to be evaluated.

## 12. Next step

Continue Chapter 2 and study the supervised-learning algorithms in the book. Pay attention to how each algorithm learns, makes predictions, handles model complexity, and uses its parameters or options.
