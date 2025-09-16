# Cost Function in Linear Regression - Video Notes

## Introduction

This video explains the mathematical foundation behind linear regression and how it determines the "best fit" line by defining an objective error function that can be minimized.[1][2]

## The Problem: Defining "Best"

When finding the best possible line to fit data, there must be an **objective way of defining what is "best"**. Visual assessment alone isn't sufficient - we need a mathematical approach to compare different lines and determine which provides superior performance.

## Error Function Development

### Single Point Error

For a single data point with input **xi** (which can be n-dimensional) and output **yi**, if our line predicts:

$$ \text{prediction} = m*1x*{i1} + m*2x*{i2} + ... + m*nx*{in} + c $$

The **error for this point** is:
$$ \text{error} = y_i - \text{prediction} $$

### Total Error - First Attempt

The initial approach might be to sum all individual errors:
$$ \text{Total Error} = \sum_i (y_i - \text{prediction}\_i) $$

**Problem**: Positive and negative errors cancel each other out, making this approach flawed.[5]

### Absolute Value Approach

A better approach uses absolute values to prevent cancellation:
$$ \text{Total Error} = \sum_i |y_i - \text{prediction}\_i| $$

**Problem**: This linearly punishes errors, treating a line closer to some points but farther from others the same as a line equidistant from all points.[7]

## The Squared Error Solution

### Why Squared Errors?

The optimal approach uses **squared errors** because:

1. **No cancellation**: All errors become positive
2. **Non-linear punishment**: Larger errors are penalized more heavily than smaller ones
3. **Encourages balanced fit**: Prevents the line from being extremely close to some points while very far from others

### Mathematical Formulation

**For 1D (single feature)**:
$$ \text{Cost Function} = \sum_i (y_i - mx_i - c)^2 $$

**For nD (multiple features)**:
$$ \text{Cost Function} = \sum*i (y_i - \sum_j m_j x*{ij} - c)^2 $$

This is also known as the **Mean Squared Error (MSE)** when divided by the number of data points.[1][5]

## Finding Optimal Parameters

### Optimization Goal

Find values of **m** (slope) and **c** (intercept) that minimize the cost function:
$$ \text{minimize } C(m,c) = \sum_i (y_i - mx_i - c)^2 $$

### Mathematical Solution

Use **partial derivatives** and set them to zero :[4]

1. $$ \frac{\partial C}{\partial m} = 0 $$
2. $$ \frac{\partial C}{\partial c} = 0 $$

### Derivation Example

Taking the partial derivative with respect to **m**:

$$ \frac{\partial C}{\partial m} = \sum_i 2(y_i - mx_i - c)(-x_i) = 0 $$

Simplifying:
$$ \sum_i x_i y_i - m\sum_i x_i^2 - c\sum_i x_i = 0 $$

Dividing by **n** (number of points):
$$ \overline{xy} - m\overline{x^2} - c\overline{x} = 0 $$

Where the bars represent means of the respective terms.

## Key Properties

### Quadratic Nature

The cost function is **quadratic in both m and c**, creating a parabola-shaped surface with a single global minimum.[2]

### Closed-Form Solution

Unlike some optimization problems, linear regression has a **closed-form analytical solution** - you can solve the system of equations directly to find optimal parameters without iterative methods.

## Summary

The cost function approach provides:

1. **Objective measurement** of line quality
2. **Mathematical framework** for finding optimal parameters
3. **Preference for balanced fits** over extreme cases
4. **Foundation for gradient descent** and other optimization techniques

This mathematical foundation enables linear regression to automatically find the best possible line for any dataset, moving beyond visual approximation to precise optimization.[8]

```
[1](https://www.geeksforgeeks.org/machine-learning/what-is-the-cost-function-in-linear-regression/)
[2](https://builtin.com/machine-learning/cost-function)
[3](https://www.kaggle.com/general/156593)
[4](https://www.youtube.com/watch?v=yt7fzvwfWHs)
[5](https://www.simplilearn.com/tutorials/machine-learning-tutorial/cost-function-in-machine-learning)
[6](https://www.geeksforgeeks.org/machine-learning/ml-linear-regression/)
[7](https://www.topcoder.com/thrive/articles/introduction-to-linear-regression)
[8](https://www.shiksha.com/online-courses/articles/cost-function-in-machine-learning/)
```
