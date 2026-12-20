# Day 1 — Introduction to Machine Learning

**Date:** 12 December 2026  
**Status:** Completed  
**Reading scope:** Chapter 1 introduction, approximately pages 1–4, before the section titled “Knowing Your Task and Knowing Your Data.”

## What is machine learning?

Machine learning (ML) is a field at the intersection of statistics, artificial intelligence, and computer science. It is concerned with learning useful patterns from data and using those patterns to make predictions or decisions.

A simple way to remember it is: **learn patterns from data and use them on new examples.** It is not just storing the examples or manually writing every decision rule.

## Why is machine learning useful?

The examples discussed include:

- Movie and food recommendations.
- Product recommendations while shopping online.
- Recognising friends in photographs and organising photos.
- Personalised recommendations and experiences on platforms such as Facebook, Amazon, and Netflix.

Large online platforms can use multiple ML models for different purposes. ML often works behind the scenes as one component of a larger product.

## Why not write every rule by hand?

Traditional programs often use explicit rules, conditions, and `if`/`else` statements. This is suitable when the rules are clear and manageable. For complex tasks, manually written rules can become difficult to design and maintain.

Challenges identified in the reading and my notes:

- A programmer has to write and maintain many rules for a specific task.
- Changing conditions may require changing existing rules.
- Designing reliable rules requires detailed understanding of the problem.
- Tasks such as image recognition are difficult to describe completely through hand-written conditions because images vary in content, angle, lighting, and background.

**Clarification:** Traditional programming remains useful. The limitation is not that `if`/`else` is bad; it is that rule-based logic can be brittle for complex problems with many variations.

## Supervised learning — first introduction

Supervised learning uses examples where the input and the known expected output are provided during training. The model learns a relationship from these examples and then uses it to predict outputs for new inputs.

- **Input / features (X):** information supplied to the model.
- **Target / label (y):** the known output associated with a training example.

Good data is important, but it does not guarantee perfect predictions. The data must represent the problem, and model performance must be evaluated.

## Main takeaway

Machine learning provides a way to learn patterns from data instead of manually defining every rule. Its usefulness depends on understanding the problem, using relevant data, and checking whether what was learned works on new examples.

## Recall questions

1. Which three fields are closely connected to machine learning?
2. Give three everyday examples of ML applications.
3. Why can manually written rules become difficult for image recognition?
4. What are input features and target labels in supervised learning?
5. Why is good training data important but not a guarantee of perfect results?
