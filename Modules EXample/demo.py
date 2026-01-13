""" import calc
#or
#from calc import add,sub,mul,div

a = 10
b = 32

c = calc.add(a,b)
print(c)
 """

""" import calc

print("It's time to Calculate") """

from calc import add

def fun1():
    add()
    print("From fun1")

def fun2():
    print("From fun2")


def main():
    fun1()
    fun2()

main()