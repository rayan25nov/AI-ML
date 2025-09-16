# Coefficient of Determination (R²) - Video Notes

## Why Visual Assessment Isn't Enough

The instructor explains that simply drawing lines and visually inspecting data points is inadequate for evaluating algorithm performance, especially for datasets with multiple features. While 2D and 3D graphs are comprehensible, datasets with n features become impossible to visualize effectively.[1][2]

## Need for Objective Scoring

An objective scoring method is essential to:

- Compare different algorithms systematically
- Evaluate performance on datasets with any number of features
- Provide consistent, reproducible performance metrics

## Coefficient of Determination Formula

The **Coefficient of Determination (R²)** is defined as:

$$ R² = 1 - \frac{u}{v} $$

Where:

- **u** = $$\sum (y_i^{true} - y_i^{predicted})^2$$ (Sum of Squared Errors)
- **v** = $$\sum (y_i^{true} - \overline{y}^{true})^2$$ (Total Sum of Squares)

This can also be written as:
$$ R² = 1 - \frac{SSE}{TSS} $$

## Score Interpretation

### Score Range

- **Typical range**: 0 to 1 (higher is better)
- **Can be negative**: When predictions are worse than simply using the mean
- **Perfect score (1.0)**: When predictions exactly match true values
- **Baseline score (0.0)**: When predictions are as good as predicting the mean[3][4]

### Understanding the Components

**Numerator (u)**: Measures actual prediction errors - how far predicted values deviate from true values

**Denominator (v)**: Represents the "worst case" baseline - the error when always predicting the mean output value[5]

## Practical Implementation

### Using Scikit-learn

The instructor demonstrates using the built-in `score()` function:

```python
# Calculate R² score
test_score = algorithm.score(X_test, y_test)
train_score = algorithm.score(X_train, y_train)
```

The function automatically:

1. Makes predictions for given X values
2. Compares predictions with true y values
3. Calculates and returns the R² score[6]

## Example Results

In the demonstration:

- **Test score**: 0.611
- **Training score**: Comparable performance
- The algorithm performed reasonably well on both datasets

## Important Considerations

### Score Context Dependency

What constitutes a "good" score varies significantly by:

- **Data type and complexity**
- **Domain requirements** (some fields expect 0.9+, others accept 0.6-0.7)
- **Problem difficulty**

### Variability Due to Random Splitting

Since `train_test_split()` randomly divides data:

- **Scores can vary** between runs
- **Model parameters** (slope, intercept) may change
- **Different data points** in training/testing sets affect results[7]

## Key Takeaways

1. **R² provides objective performance measurement** independent of feature count
2. **Scores between 0-1 indicate** varying levels of model effectiveness
3. **Implementation is automated** in scikit-learn through the `score()` method
4. **Context matters** when interpreting whether scores are acceptable
5. **Random data splitting** introduces variability in results across runs

The Coefficient of Determination serves as the standard metric for regression model evaluation, offering a mathematical foundation for comparing algorithm performance beyond visual inspection.[8][9]

```
[1](https://www.scribbr.com/statistics/coefficient-of-determination/)
[2](https://en.wikipedia.org/wiki/Coefficient_of_determination)
[3](https://www.geeksforgeeks.org/maths/r-squared/)
[4](https://byjus.com/maths/coefficient-of-determination/)
[5](https://arize.com/blog-course/r-squared-understanding-the-coefficient-of-determination/)
[6](https://www.mathworks.com/help/stats/coefficient-of-determination-r-squared.html)
[7](https://statisticsbyjim.com/regression/interpret-r-squared-regression/)
[8](https://www.investopedia.com/terms/c/coefficient-of-determination.asp)
[9](https://online.stat.psu.edu/stat462/node/95/)
[10](https://www.khanacademy.org/math/ap-statistics/bivariate-data-ap/assessing-fit-least-squares-regression/v/r-squared-or-coefficient-of-determination)
```
