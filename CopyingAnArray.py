from numpy import *

""" arr1 = array([1, 2, 3, 4, 5])
arr2 = array([6, 7, 8, 9, 10])

arr3 = arr1 + arr2

print(arr3) """

""" arr1 = array([11, 2, 7, 4, 5])

print(sqrt(arr1))
print(min(arr1))
print(max(arr1))
print(sort(arr1)) """



""" arr1 = array([1, 2, 3, 4, 5])
arr2 = array([6, 7, 8, 9, 10])

print(concatenate(arr1,arr2)) """




""" arr1 = array([1, 2, 3, 4, 5])

arr2 = arr1

print(arr1)
print(arr2)

print(id(arr1))
print(id(arr2)) """



#view function is used to copy an array with different id
#shallow copy

""" arr1 = array([1, 2, 3, 4, 5])

arr2 = arr1.view()

arr1[1] = 7 # it changes values for both

print(arr1)
print(arr2)

print(id(arr1))
print(id(arr2))  """



#deep copy

arr1 = array([1, 2, 3, 4, 5])

arr2 = arr1.copy()

arr1[1] = 7 # it changes values for arr1 only

print(arr1)
print(arr2)

print(id(arr1))
print(id(arr2))
