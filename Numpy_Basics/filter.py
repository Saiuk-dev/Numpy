import numpy as np

arr = np.array([41, 42, 43, 44])

#create an empty list
new_arr = []

for i in arr:
    if i>=42:
        new_arr.append(True)
    else:
        new_arr.append(False)

newarr = arr[new_arr]

print(new_arr)
print(newarr)

#2nd way
filterarr = arr>41
newarr = arr[filterarr]
print(newarr)
