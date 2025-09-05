import numpy as np 
arr = np.array([1,2,3,4,5])
print(arr)
print(arr.ndim)   #Check dimesnsion
print(arr.shape)  #check elements of array 
print(arr.size)   #element
print(arr.dtype)  #data type of element


arr = np.array([2.4,5.6,7.8,4.2])
print(arr)
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)  

#Create array from list 


b = np.array([[1,2],[3,4]])
print(b)
print(b.ndim)
print(b.shape)
print(b.size)
print(b.dtype)

#numpy array using function
print(np.arange(0,10,2))
print(np.arange(5,200,5))
print(np.arange(200,0,5))

print(np.zeros((2,4)))
print(np.zeros((5,5)))
print(np.eye(3))
print(np.eye(4))