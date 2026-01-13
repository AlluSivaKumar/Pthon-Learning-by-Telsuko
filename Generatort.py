""" def topten():
    yield 4
    yield 5
    yield 6
    yield 7

values = topten()
print(next(values))
print(next(values))
print(next(values))
print(next(values))

print("Using for loop")
for i in topten():
    print(i) """


def topten():

    n = 1
    while n <= 10:
        sq = n * n
        yield sq
        n += 1
    

values = topten()
for i in values:
    print(i)