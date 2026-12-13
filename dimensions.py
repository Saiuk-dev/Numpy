#dimensions in array
import numpy as np

a = np.array(42)
b = np.array([1,2,3,4,5])
c = np.array([[1,2,3],[4,5,6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

#Higher Dimensional Arrays
e = np.array([1,2,3,4,5], ndmin=5)

# print(a)
# print(a.ndim)
# print(a.size)
# print(a.shape)
# print()

# #1D
# print(b)
# print(b.ndim)
# print(b.size)
# print(b.shape)
# print()

# #2D
# print(c)
# print(c.ndim)
# print(c.size)
# print(c.shape)
# print()

# #3d
# print(d)
# print(d.ndim)
# print(d.size)
# print(d.shape)
# print()

#Higher Dimensional Arrays
print(e)
print(e.ndim)
print(e.size)
print(e.shape)