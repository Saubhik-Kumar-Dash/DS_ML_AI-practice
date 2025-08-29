import numpy as np

# starter
"""print(np.__version__)

arr = np.array([1, 2, 3, 4])
arr2 = arr * 2

print(arr)
print(arr2)"""

# dimensions of numpy array
"""arr = np.array('a')     
print(arr.ndim)         # 0D numpy array


arr1 = np.array([1, 2, 3, 4])
print(arr1.ndim)        # 1D numpy array


arr2 = np.array([[1, 2, 3, 4], 
                 [5, 6, 7, 8],
                 [10, 11, 12, 13]])
print(arr2.ndim)        # 2D numpy array
"""

"""arr3 = np.array([[[1, 2, 3], [4, 5, 6]], 
                 [[7, 8, 9], [10, 11, 12]],
                 [[13, 14, 15], [16, 17, 18]]])
print(arr3.ndim)        # 3D numpy array (each 2D array in the separate line)

print(arr3.shape)

# indexing
print(arr3[0][0][0])    # chain indexing
print(arr3[1, 1, 1])    # multidimensional indexing

sum = arr3[1, 0, 2] + arr3[0, 1, 2] +arr3[2, 1, 0] + arr3[2, 0, 1]
print(sum)

num = int(f"{arr3[1,0,2]}{arr3[0,1,2]}{arr3[2,1,0]}{arr3[2,0,1]}")
print(num)"""


# slicing: array[start:end:step]
"""arr = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9, 10, 11, 12],
                [13, 14, 15, 16]])

# row selection
print(arr[0:2])     # takes rows 0 and 1
print(arr[::-1])    # all row reversed
print(arr[::2])     # select row 0-3, every 2nd row starting at index 0.
print(arr[1:2])     # takes only row 1
print(arr[0:4:2])   # same as arr[::2]
print(arr[::-2])    # from end take every 2nd row"""

"""# column selection
print(arr[:, 0])    # all column
print(arr[:, 0:3])  # skip last column
print(arr[:, 1:1])  # Slice starts at column index 1 and ends at column index 1 (exclusive) So it selects nothing
print(arr[:, ::2])  # skipping every 2nd column
print(arr[:, ::-1]) # reverse all column
print(arr[:, ::-2]) # reverse but every 2nd column

print(arr[0:2, 0:2])
print(arr[2:, 0:2])"""


# scalar arithmetic and broadcasting
"""arr = np.array([1, 2, 3])
print(arr + 2)
print(arr - 2)
print(arr * 2)
print(arr / 2)
print(arr ** 2)"""

# vector arithmetic and broadcasting
"""arr = np.array([1.01, 2.5, 3.99])
print(np.sqrt(arr))
print(np.round(arr))
print(np.pi)"""

"""radii = np.array([1, 2, 3])
print(np.pi * radii ** 2) 

radii = np.array([1, 2, 3])  
areas = np.pi * radii ** 2    # area of circle

print(np.round(areas, 2))   # round to 2 decimal places"""

# Element-wise arithmetic
"""a1 = np.array([1, 2, 3])
a2 = np.array([4, 5, 6])

print(a1 + a2)
print(a1 - a2)
print(a1 * a2)
print(a1 / a2)
print(a1 ** a2)

# Comparison 
print(a1 == 2)
print(a1 >= 2)
print(a2 <= 5)

a2[a2 < 5] = 50
print(a2)"""


# broadcasting
"""arr1 = np.array([[1, 2, 3, 4]])
arr2 = np.array([[1], [2], [3], [4]])

print(arr1.shape)
print(arr2.shape)

arr3 = np.array([[1, 2, 3, 4, 5],
                [5, 6, 7, 8, 9]])
print(arr3.shape)

print(arr1 + arr2)
print(arr1 * arr2)
print(arr1 + arr3)"""

# multiply table in an array
a1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])

a2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]]) 

print(a1 * a2)