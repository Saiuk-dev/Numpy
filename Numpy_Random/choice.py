from numpy import random

arr = random.choice([7,10,18,45],p=[0.6,0.1,0.3,0], size=(1))
print(arr)

#Unifrom distribution
x = random.uniform(low=10,high=50,size=5)
print("Unifrom Distribution",x)

#normal distribution
y = random.normal(loc=60,scale=10,size=5)  #LOC = mean , scale = Standard deviation
print("Normal Distribution",y)

#binomial distribution
z = random.binomial(n=10,p=0.5,size=5)
print("Binomial Distrinution",z)

#Poisson Distribution
a = random.poisson(lam=5,size=10)
print("Poisson Distribution",a)

#Exponential Distribution
b = random.exponential(scale=5,size=10)
print("Exponential Distribution",b)