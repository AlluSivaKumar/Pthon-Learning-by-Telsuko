#pass List to a function

def count(lst):
    even = 0
    odd = 0

    for i in lst:
        if i%2 == 0:
            even = even + 1
        else:
            odd = odd + 1

    return even,odd


lst = [20,14,32,67,23,45,28]
even , odd = count(lst)
print("Even: ",even)
print("Odd: ",odd)
