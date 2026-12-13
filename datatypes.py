import numpy as np

arr = np.array([1, 2, 3, 4])
print(arr)
print(arr.dtype)

arr1 = np.array(['apple', 'banana', 'cherry'])

print(arr1.dtype)

arr2 = np.array([1, 2, 3, 4], dtype='S')

print(arr2)
print(arr2.dtype)

arr3 = np.array([1, 2, 3, 4], dtype='i4')

print(arr3)
print(arr3.dtype)

#Change Datatype

arr4 = np.array([1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2.0])
newarr = arr4.astype(int)
print(newarr)
print(newarr.dtype)