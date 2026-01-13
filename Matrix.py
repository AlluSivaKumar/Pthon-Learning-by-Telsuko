from numpy import *

""" arr1 = array([ 
    [1,2,3],
    [4,5,6]
    ])


print(arr1.dtype)
print(arr1.shape) #return rows and columns


arr2 = arr1.flatten() #converts 2d array to 1d array
print(arr2)


arr3 = arr2.reshape(3,2)
print(arr3) """



""" arr1 = array([
    [1,2,3,6,2,9],
    [4,5,6,7,5,3]
    ])

arr2 = arr1.flatten()

arr3 = arr2.reshape(2,2,3) # gives output as 3D Array
print(arr3) """



""" arr1 = array([
    [1,2,3,6],
    [4,5,6,7]
    ])

m = matrix(arr1) # matric has more operations
print(m)

m1 = matrix('1,2;3,4;5,7')
print(m1)
print(diagonal(m1))
print(m1.max()) """



m1 = matrix('5,1,2;2,3,4;8,5,7')
m2 = matrix('4,4,2;2,3,6;5,5,2')

#multiply 2 matrices -> it's done automatically when we use * operator
m3  = m1 * m2
print(m3)