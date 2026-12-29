import numpy as np 

a = np.arange(12)
np.sum(a)
print("Sum of all elements in a:", np.sum(a))

print("Sine of all elements in a:", np.sin(a))

print("Cosine of all elements in a:", np.cos(a))


# sigmoid function
#            1
# sigmoid(x) = ─────────────
#            1 + e^(-x)


def sigmoid(x):
    return 1 / (1 + np.exp(-x))
print("Sigmoid of all elements in a:", sigmoid(5))



# mean square error (MSE) is a common loss function used in regression problems. It measures the average squared difference between the predicted values and the actual values.
# MSE = average of (actual − predicted)²

def mean_squared_error(actual, predicted):
    return np.mean((actual - predicted) ** 2)
print("MSE of a and 5:", mean_squared_error(10, 5))


# working with the missing values in numpy

# Create an array with some missing values
a = np.array([1, 2, np.nan, 4, 5, np.nan])  

# to check for missing values 
print("Check for missing values in a:", np.isnan(a))

# to remove missing values
print("Array with missing values removed:", a[~np.isnan(a)])























