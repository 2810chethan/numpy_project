import numpy as np

print("---- Broadcasting Examples ----")

# Scalar + Array
a = np.array([1, 2, 3])
print(a + 2)

# Same shape
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)

# Broadcasting 2D + 1D
a = np.array([[1, 2, 3],
              [4, 5, 6]])
b = np.array([10, 20, 30])
print(a + b)

# Column broadcasting
a = np.array([[1], [2], [3]])
b = np.array([10, 20, 30])
print(a + b)