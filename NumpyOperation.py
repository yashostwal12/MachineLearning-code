#Indexing
import numpy as np 
a = np.array([[1,2,3],[4,5,6]])
print(a)
print(a[1,2])
print(a[1,1])
print(a[0,1])
print(a[1,:])
print(a[0,:])

a = np.array([1,2,3])
b = np.array([4,5,6])
print(a + b)
print(a - b)
print(a * b)
print(a**2)

a = np.array([1,2,3])
print(a==1)
print(a<3)
print(a>1)
print(a!=3)   

# universal function and trignometric
print(np.sqrt([1,4,9]))
print(np.exp([1,2]))
print(np.sin([0,np.pi/2]))
print(np.cos([0,np.pi/2]))

#Broadcasting 
a = np.array([[1],[2],[3]])   #Perform addition with al indices of 1_D array
b = np.array([4,5,6])
print(a + b)

# reshaping 
a = np.array([[1,2],[3,4],[5,6]])
print(a)
print(a.reshape(2,3))
print(a.flatten())     #all in !-D 

#Aggregation and statistics 
a = np.array([[1,2,3],[4,5,6]])
print(np.sum(a))   #Addition of all the elements 

b = np.array([[4,6,7],[8,9,6]])
print(np.sum(b))
print(np.mean(b))    #Average
print(np.max(b))
print(np.min(b))

a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
print(a)
print(b)
print(a.dot(b))
print(a+b)

#Random in Numpy
print(np.random.seed(0))
print(np.random.rand(2,2))    #Randomly generate 2 rows 2 columns
print(np.random.rand(2,4))
print(np.random.randint(1,10,size=8))
print(np.random.randint(1,20,size=8))