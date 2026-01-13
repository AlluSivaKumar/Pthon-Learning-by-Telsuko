#LAMBDA - ANYNOMOUS ---> functions without name 

from functools import reduce

""" def sqare(a):
    return a * a

print(sqare(3)) """

#or

""" f = lambda a : a*a #f is a variable represent to a function
add  = lambda a,b: a + b

result = f(5)
print(result)

result2 = add(3,6)
print(result2) """

#FILTER MAP REDUCE Functions

nums = [3,2,6,8,4,6,2,9]

#FILTER
def is_even(n):
    return n % 2 == 0

evens = list(filter(is_even,nums))
#print(evens)  #[2, 6, 8, 4, 6, 2]

evens2 = list(filter(lambda n : n % 2 == 0, nums))
#print(evens2)




#MAP
def update(n):
    return n * 2

doubles = list(map(update,evens))
#print(doubles)

doubles2 =  list(map(lambda n : n*2,evens))
#print(doubles2)


def add_all(a,b):
    return a + b

sum = reduce(add_all,doubles) #reduce() elongs to function toos (fun tools)module
sum2 = reduce(lambda a,b : a + b , doubles)

print(sum2)

