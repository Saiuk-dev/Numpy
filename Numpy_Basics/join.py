import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1,arr2))

print(arr)

arr3 = np.array([[1, 2], [3, 4]])

arr4 = np.array([[5, 6], [7, 8]])

arr5 = np.concatenate((arr3,arr4),axis=1)

print(arr5)
print(np.concatenate((arr3,arr4),axis=0))

#Stacking 
#Vertical stacking - It stacks arrays on top of each other (row-wise).
print(np.vstack((arr3,arr4)))

#Horizontal stacking - It stacks arrays side by side (column-wise). same as np.concatenate(axis=1)
print(np.hstack((arr3,arr4)))

#Depth stacking - It stacks arrays along a third dimension (depth).
print(np.dstack((arr3,arr4)))