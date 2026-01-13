#defining a function and calling a function

""" #defining a function
def greet():
    print("Good Morning!")
    print("welcome to the program!")

#calling a function
greet()

#you can call the function multiple times
greet()
greet()
greet()  """



""" def add(a,b):
    return a + b

print(add(5,7))
print(add(23,67)) """



""" def add_sub(a,b):
    return a + b, a - b

print(add_sub(10,5)) """



""" def update(x):

    print(id(x))

    x = 8
    print(id(x))
    print(x)

a = 10
print(id(a))
print(update(10))
update(a)
print(a) """


#Tupes of arguments
""" 
1.Formal arguments
2.Actual arguments
    1.positional arguments
    2.keyword arguments
    3.default arguments
    4.variable length arguments
 """

""" def add(a,b):
    c = a+b
    print(c)

add(2,3) """

def person(name,age = 18):
    print("Name:",name)
    print("Age:",age)

person('navin',38)

#keyword arguments
person(age=38,name='navin')

#default arguments
person('navin')



def sum(a, *b): #*b meand multiple values (here b is tuple now)
    print(a)
    print(b)
    c = a
    for i in b:
        c = c + i
    print(c)

#variable length arguments
sum(2,6,2,4)
