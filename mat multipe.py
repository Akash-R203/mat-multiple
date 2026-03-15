# Import required library
import numpy as np
import pandas as pd

# Example dataset (student marks)
data = {
    "Math": [80, 75, 90],
    "Science": [85, 70, 95],
    "English": [78, 72, 88]
}

# Convert dataset into DataFrame
df = pd.DataFrame(data)

print("Dataset:")
print(df)

# Convert dataset to matrix
A = df.values

print("\nMatrix A:")
print(A)

# Create another matrix (weights)
B = np.array([
    [0.3],
    [0.4],
    [0.3]
])

print("\nMatrix B (Weights):")
print(B)

# Matrix multiplication
result = np.dot(A, B)

print("\nResult of Matrix Multiplication (Weighted Score):")
print(result)