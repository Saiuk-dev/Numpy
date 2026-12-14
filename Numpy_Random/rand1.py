#import numpy as np
from numpy import random

#Generate a random integer from 0 to 100:
x = random.randint(0,100)
print(x)

#Generate randeom float
y = random.rand(5)
print(y)

#Generate random array
z = random.randint(100,size=(5))
z1 = random.randint(100,size=(3,5)) #2d array 
print(z)
print(z1)

#Choice a random number from array
z2 = random.choice([3,4,5,6,7])
print(z2)

#