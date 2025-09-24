
def simple_linear_regression(x, y):
    """
    Computes the slope and intercept of a simple linear regression model.

    Args:
        x: A list of numbers representing the independent variable.
        y: A list of numbers representing the dependent variable.

    Returns:
        A tuple containing the slope (m) and intercept (c).
    """
    n = len(x)
    if n != len(y):
        raise ValueError("Input lists must have the same length.")

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
    denominator = sum((xi - mean_x) ** 2 for xi in x)

    if denominator == 0:
        raise ValueError("Cannot perform linear regression with a vertical line (denominator is zero).")

    m = numerator / denominator
    c = mean_y - m * mean_x

    return m, c

def predict(x, m, c):
    """
    Predicts the dependent variable (y) for a given independent variable (x)
    using the linear regression model.

    Args:
        x: The independent variable.
        m: The slope of the regression line.
        c: The intercept of the regression line.

    Returns:
        The predicted dependent variable (y).
    """
    return m * x + c

if __name__ == '__main__':
    # Sample data
    x_train = [1, 2, 3, 4, 5]
    y_train = [2, 4, 5, 4, 5]

    # Calculate slope and intercept
    slope, intercept = simple_linear_regression(x_train, y_train)

    print(f"Slope (m): {slope}")
    print(f"Intercept (c): {intercept}")

    # Predict a new value
    new_x = 6
    predicted_y = predict(new_x, slope, intercept)
    print(f"For x = {new_x}, predicted y = {predicted_y}")
