#1
"""import numpy as np

array_1D = np.array([1,2,3,4,5,6,7,8,9,10])
array_2D = np.array([[1,2,3]], [[7,8,9]])   # invalid syntax for creating a 2D NumPy array

print(array_1D)
print(array_2D)"""

import numpy as np

a1 = [1,2,3,4,5,6,7,8,9,10]
a2 = [[1,2,3], [4,5,6]]

array_1D = np.array(a1)
array_2D = np.array(a2)

print(array_1D)
print(array_2D)


#2
import numpy as np

a = np.array([2, 4, 6, 8, 10])
b = np.array([1, 3, 5, 7, 9])

element_sum = np.sum([a,b], axis=0)
dot = np.dot(a,b)

print(element_sum)
print(dot)


#3
arr = np.array([10, 20, 30, 40, 50, 60])

first_3 = arr[:3]
last_3 = arr[-3:]
every_2nd = arr[::2] 

print(first_3)
print(last_3)
print(every_2nd)


#4
data = np.random.randint(1, 101, size=10)

mean = np.mean(data)
median = np.median(data)
max_val = np.max(data)
min_val = np.min(data)
total_sum = np.sum(data)


print(mean, median, max_val, min_val, total_sum)

#5
arr = np.random.randint(1, 51, size=(4, 4))
arr2 = arr.copy()
arr2[arr2 > 25] = 0
print(arr2)
