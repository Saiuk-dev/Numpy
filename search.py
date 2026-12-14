import numpy as np

arr = np.array([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
print(np.where(arr==7))

#Find the indexes where the values are odd:
print(np.where(arr%2 ==1))

#Find the indexes where the values are even:
print(np.where(arr%2 ==0))

x = np.sort(arr)
x = np.searchsorted(arr,[7,6,5],side='right')
print(x)