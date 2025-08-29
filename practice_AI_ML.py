# day1
"""import random
import statistics  # This module has ready-made math functions

# Step 1: Generate data
a = [random.randint(1, 100) for _ in range(20)]
print("Data:", a)

# Step 2: Calculate median (your function is perfect)
def calculate_median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n % 2 == 1:
        median = sorted_data[n // 2]
    else:
        mid1 = sorted_data[n // 2 - 1]
        mid2 = sorted_data[n // 2]
        median = (mid1 + mid2) / 2
    return median

# Step 3: Calculate standard deviation
def calculate_std_dev(data):
    return statistics.stdev(data)  # sample standard deviation

# Step 4: Combine results
results = {
    "median": calculate_median(a),
    "std_dev": calculate_std_dev(a)
}

print("Results:", results)


# numpy method
import numpy as np

# Step 1: Generate random integers (1 to 100, size = 20)
data = np.random.randint(1, 101, size=20)
print("Data:", data)

# Step 2: Median and Standard Deviation (NumPy functions)
median_value = np.median(data)
std_dev_value = np.std(data, ddof=1)  # ddof=1 → sample std deviation (like statistics.stdev)

# Step 3: Combine results in dictionary
results = {
    "median": median_value,
    "std_dev": std_dev_value
}

print("Results:", results)
"""

# day2
"""import numpy as np

arr = np.arange(1, 10).reshape(3, 3)
middle_column = arr[:, 1]  # All rows, column index 1
print(arr)
print(middle_column)

arr = np.arange(1, 11)
arr[arr % 2 != 0] = -1
print(arr)

arr = np.arange(12).reshape(3, 4)
print(arr)

arr = np.arange(16).reshape(4, 4)
arr = arr + np.array([1, 2, 3, 4])  # Broadcasting
print(arr)"""

import numpy as np

# 1. Create a NumPy array from 1 to 20
arr = np.arange(1, 21)

# (a) Extract all even numbers using boolean indexing
even_numbers = arr[arr % 2 == 0]
print("Even numbers:", even_numbers)

# (b) Extract numbers at positions 3, 7, and 9 using fancy indexing
# Positions are 0-based indexing
selected_positions = arr[[3, 7, 9]]
print("Numbers at positions 3, 7, 9:", selected_positions)


# 2. Create a 4×5 matrix with values from 1 to 20
matrix = np.arange(1, 21).reshape(4, 5)

# (a) Extract the 2nd row and 4th column
second_row = matrix[1]              # Row index 1
fourth_col = matrix[:, 3]           # Column index 3
print("2nd Row:", second_row)
print("4th Column:", fourth_col)

# (b) Extract sub-matrix of first 2 rows and first 3 columns
sub_matrix = matrix[:2, :3]
print("Sub-matrix (first 2 rows & 3 columns):\n", sub_matrix)


# 3. Create array from 1 to 12, reshape to 3×4, then flatten
arr_reshaped = np.arange(1, 13).reshape(3, 4)
arr_flattened = arr_reshaped.flatten()
print("Flattened array:", arr_flattened)


# 4. Broadcasting
matrix_3x4 = np.arange(1, 13).reshape(3, 4)

# (a) Add a 1D array [10, 20, 30, 40] to each row
row_add = matrix_3x4 + np.array([10, 20, 30, 40])
print("After adding row vector:\n", row_add)

# (b) Multiply a column vector [1, 2, 3] with each row
col_multiply = matrix_3x4 * np.array([[1], [2], [3]])
print("After multiplying column vector:\n", col_multiply)


# 5. Random matrix and statistics
rand_matrix = np.random.randint(1, 101, size=(5, 5))

# (a) Mean of each row
row_means = np.mean(rand_matrix, axis=1)
print("Row means:", row_means)

# (b) Max value of each column
col_max = np.max(rand_matrix, axis=0)
print("Column max values:", col_max)
