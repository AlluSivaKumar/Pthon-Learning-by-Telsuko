""" 

ALL VALUES IN THE ARRAY ARE SAME DATA TYPE 
-arrays dont have fixed size in python

"""

from array import *

""" import array as array """

""" 

vals = arr.array('i',[5,9,8,4,2,-8]) """

""" print(vals)

print(vals.buffer_info()) # returns size of the array
print(vals.typecode)

vals.reverse()
print(vals) """

""" for i in range(len(vals)):
    print(vals[i])

vals2 = arr.array('u',['c','r','w','t'])
for i in range(len(vals2)):
    print(vals2[i]) """


arr = array('i',[])

n = int(input("Enter number of elements you want to add: "))

for i in range(n):
    x = int(input("Enter the values : "))
    arr.append(x)

print(arr)

k = 0 #for indexing
val = int(input("Enter the value you want to search : "))
for e in arr:
    if e ==  val:
        print(k)
        break
    k += 1
    
print(arr.index(val))

