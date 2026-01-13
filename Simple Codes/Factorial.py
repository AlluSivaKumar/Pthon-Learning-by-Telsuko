def fact(n):
    res = 1

    if n >= 0:
        for i in range(1,n+1):
            res = res * i

        print(f"Fact of {n} is : {res}")
    
    else:
        print("You enterd negative number")

n = int(input("Enter a number: "))
fact(n)

