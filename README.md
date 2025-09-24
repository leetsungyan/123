# Simple Linear Regression in Python

This project provides a simple implementation of a linear regression model in Python.

## Description

The `linear_regression.py` script calculates the slope and intercept for a simple linear regression model given a set of data points (x, y). It also includes a function to predict a new `y` value for a given `x`.

## Getting Started

### Prerequisites

*   Python 3.x

### Running the script

To run the script, simply execute the following command in your terminal:

```bash
python linear_regression.py
```

## Example Usage

The script includes sample data to demonstrate its functionality.

```python
# Sample data
x_train = [1, 2, 3, 4, 5]
y_train = [2, 4, 5, 4, 5]
```

### Output

Running the script with the sample data will produce the following output:

```
Slope (m): 0.6
Intercept (c): 2.2
For x = 6, predicted y = 5.8
```

## Code Overview

### `simple_linear_regression(x, y)`

This function takes two lists, `x` and `y`, and returns the slope (`m`) and intercept (`c`) of the regression line.

### `predict(x, m, c)`

This function takes a new `x` value and the calculated slope and intercept to predict the corresponding `y` value.
