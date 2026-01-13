# ERROR
#Three types of errors can occur in Python: syntax errors, runtime errors, and logical errors.

# LOGICAL ERRORS
a = 5
b = 0

try:
    print("resource open")
    print(a/b)
    k = input("Enter a number: ")
    print(k)
    #print("resource closed")
except ZeroDivisionError as e:
    print(e)
    print("Hey you cannot divided by zer0")
    #print("resource closed")
except Exception as e:
    print("Something went wrong")
finally:
    print("resource closed")


print("Byeee")

