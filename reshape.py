import numpy as np 

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
#1d to 2d
newarr = arr.reshape(4,3)

print(newarr)
#1d to 3d
print(arr.reshape(2,3,2)) 

#raturns original array so its a view 

arr1 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
#only 1 unknown dimension can be used 
print(arr1.reshape(2,2,-1))

#flatenning arrays
arrr = np.array([[1, 2, 3], [4, 5, 6]])
print(arrr.reshape(-1))